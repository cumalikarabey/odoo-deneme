#!/usr/bin/env python3
"""
Odoo'da yeni kullanıcı oluşturma scripti
Kullanım: python create_user.py <login> <email> <şifre> [is_admin]
Örnek: python create_user.py testuser test@example.com test123 True
"""

import sys
from passlib.context import CryptContext
import psycopg2

# Odoo'nun kullandığı şifre hash formatı
passwd_context = CryptContext(schemes=['pbkdf2_sha512', 'plaintext'], deprecated=['plaintext'])

def create_user(login, email, password, is_admin=False):
    """Odoo veritabanında yeni kullanıcı oluşturur"""
    
    # Şifreyi hash'le
    hashed = passwd_context.hash(password)
    
    # Veritabanına bağlan
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        database='odoo_db',
        user='odoo',
        password='odoo'
    )
    cur = conn.cursor()
    
    try:
        # Önce partner oluştur
        cur.execute("""
            INSERT INTO res_partner (name, email, active, create_date, write_date)
            VALUES (%s, %s, %s, NOW(), NOW())
            RETURNING id
        """, (login, email, True))
        partner_id = cur.fetchone()[0]
        
        # Kullanıcı oluştur
        cur.execute("""
            INSERT INTO res_users (
                login, password, active, partner_id, company_id, 
                create_date, write_date
            )
            VALUES (%s, %s, %s, %s, 1, NOW(), NOW())
            RETURNING id
        """, (login, hashed, True, partner_id))
        user_id = cur.fetchone()[0]
        
        # Admin ise, admin grubuna ekle
        if is_admin:
            cur.execute("""
                SELECT id FROM res_groups WHERE name = 'Administration / Settings'
                LIMIT 1
            """)
            admin_group = cur.fetchone()
            if admin_group:
                cur.execute("""
                    INSERT INTO res_groups_users_rel (gid, uid)
                    VALUES (%s, %s)
                    ON CONFLICT DO NOTHING
                """, (admin_group[0], user_id))
        
        conn.commit()
        print(f"✓ Kullanıcı başarıyla oluşturuldu!")
        print(f"  - Login: {login}")
        print(f"  - Email: {email}")
        print(f"  - Şifre: {password}")
        print(f"  - Admin: {is_admin}")
        print(f"  - User ID: {user_id}")
        
    except psycopg2.IntegrityError as e:
        conn.rollback()
        print(f"✗ Hata: Bu login zaten kullanılıyor: {login}")
        sys.exit(1)
    except Exception as e:
        conn.rollback()
        print(f"✗ Hata: {e}")
        sys.exit(1)
    finally:
        cur.close()
        conn.close()

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("Kullanım: python create_user.py <login> <email> <şifre> [is_admin]")
        print("Örnek: python create_user.py testuser test@example.com test123 True")
        sys.exit(1)
    
    login = sys.argv[1]
    email = sys.argv[2]
    password = sys.argv[3]
    is_admin = len(sys.argv) > 4 and sys.argv[4].lower() == 'true'
    
    create_user(login, email, password, is_admin)

