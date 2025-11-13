# Odoo Projesi Kurulum Rehberi

Bu rehber, Odoo projesini yerel geliştirme ortamında ayağa kaldırmanız için gerekli adımları içerir.

## Ön Gereksinimler

✅ Python 3.11 (venv içinde kurulu)
✅ PostgreSQL 15 (kurulu)
✅ Tüm Python bağımlılıkları (yüklü)

## Kurulum Adımları

### 1. PostgreSQL Kullanıcısı ve Veritabanı Oluşturma

PostgreSQL'de `odoo` kullanıcısı ve veritabanı oluşturun:

```bash
# PostgreSQL'e bağlanın (kendi kullanıcı adınızla)
psql postgres

# PostgreSQL içinde şu komutları çalıştırın:
CREATE USER odoo WITH PASSWORD 'odoo';
ALTER USER odoo CREATEDB;
CREATE DATABASE odoo_db OWNER odoo;
\q
```

**Not:** Şifreyi değiştirmek isterseniz, `odoo.conf` dosyasındaki `db_password` değerini de güncelleyin.

### 2. Sanal Ortamı Aktifleştirme

```bash
cd /Applications/Development/corpitall/odoo-deneme
source venv/bin/activate
```

### 3. Odoo'yu Çalıştırma

#### İlk Çalıştırma (Veritabanı Oluşturma)

```bash
./odoo-bin -c odoo.conf -d odoo_db --init=base --stop-after-init
```

Bu komut:
- `odoo_db` veritabanını oluşturur
- Temel modülleri yükler
- İşlem tamamlandıktan sonra durur

#### Normal Çalıştırma

```bash
./odoo-bin -c odoo.conf -d odoo_db
```

veya sadece:

```bash
./odoo-bin -c odoo.conf
```

### 4. Odoo'ya Erişim

Tarayıcınızda şu adrese gidin:
```
http://localhost:8069
```

**Varsayılan Admin Giriş Bilgileri:**
- **Login:** `admin`
- **Şifre:** `admin`

İlk açılışta veritabanı seçim ekranı görünecektir. `odoo_db` veritabanını seçip yukarıdaki bilgilerle giriş yapabilirsiniz.

## Kullanıcı Yönetimi

### Admin Şifresini Sıfırlama

Admin şifresini sıfırlamak için:

```bash
source venv/bin/activate
python << 'EOF'
from passlib.context import CryptContext
import psycopg2

passwd_context = CryptContext(schemes=['pbkdf2_sha512', 'plaintext'], deprecated=['plaintext'])
new_password = 'yeni_sifre'
hashed = passwd_context.hash(new_password)

conn = psycopg2.connect(host='localhost', port=5432, database='odoo_db', user='odoo', password='odoo')
cur = conn.cursor()
cur.execute("UPDATE res_users SET password = %s WHERE id = 2", (hashed,))
conn.commit()
cur.close()
conn.close()
print("✓ Admin şifresi güncellendi!")
EOF
```

### Yeni Kullanıcı Oluşturma

`create_user.py` scriptini kullanarak yeni kullanıcı oluşturabilirsiniz:

```bash
source venv/bin/activate
python create_user.py <login> <email> <şifre> [is_admin]
```

**Örnekler:**
```bash
# Normal kullanıcı
python create_user.py testuser test@example.com test123

# Admin kullanıcı
python create_user.py admin2 admin2@example.com admin123 True
```

### Odoo Arayüzünden Kullanıcı Oluşturma

1. Admin olarak giriş yapın
2. **Ayarlar** > **Kullanıcılar ve Şirketler** > **Kullanıcılar**
3. **Oluştur** butonuna tıklayın
4. Gerekli bilgileri doldurun ve kaydedin

## Yaygın Komutlar

### Yeni bir modül yüklemek:
```bash
./odoo-bin -c odoo.conf -d odoo_db -i modul_adi
```

### Modülü güncellemek:
```bash
./odoo-bin -c odoo.conf -d odoo_db -u modul_adi
```

### Tüm modülleri güncellemek:
```bash
./odoo-bin -c odoo.conf -d odoo_db -u all
```

### Veritabanını sıfırlamak (DİKKAT: Tüm veriler silinir):
```bash
./odoo-bin -c odoo.conf -d odoo_db --stop-after-init
```

## Veritabanı Migrasyonları

### 1. Geliştirme sırasında şema değişiklikleri
1. Modülünüzde model alanı eklediyseniz/değiştirdiyseniz `__manifest__.py` dosyasındaki `version` değerini artırın.
2. Gerekli ise `odoo/addons/<modül>/migrations/` klasöründe `pre-migration.py` veya `post-migration.py` dosyaları oluşturun.
3. Aşağıdaki komutla modülü güncelleyin:
   ```bash
   ./odoo-bin -c odoo.conf -d odoo_db -u modul_adi
   ```
4. Log'u izleyerek (`tail -f odoo.log`) migrasyonların başarılı tamamlandığını doğrulayın.

### 2. Yeni veritabanı şeması üretmek
Koddaki tüm değişiklikleri temiz bir veritabanına uygulamak için:
```bash
./odoo-bin -c odoo.conf -d yeni_db_adi --init=base --stop-after-init
```
Bu komut modeli güncel şemayla oluşturur. Ardından modüllerinizi sırayla `-i modul_adi` veya `-u modul_adi` ile kurabilirsiniz.

### 3. Tüm modülleri topluca güncellemek
Çok sayıda modül değiştiyse:
```bash
./odoo-bin -c odoo.conf -d odoo_db -u all
```
Bu işlem uzun sürebilir, bu nedenle öncesinde veritabanı yedeği almanız önerilir:
```bash
pg_dump -U odoo -Fc odoo_db > backups/odoo_db_$(date +%Y%m%d%H%M).dump
```

### 4. Testleri migrasyonla birlikte çalıştırmak
Migrasyon sonrası durumun doğruluğunu test etmek için:
```bash
./odoo-bin -c odoo.conf -d odoo_db -u modul_adi --test-tags modul_adi --log-handler=odoo.tests:DEBUG
```
Veya çekirdek testleri çalıştırmak için:
```bash
./odoo-bin -c odoo.conf -d odoo_db --test-tags-all --test-enable
```

### 5. Sürüm yükseltme senaryoları
- Major sürüm yükseltmelerinde (ör. 18 → 19) resmi [Odoo upgrade](https://upgrade.odoo.com) servisini veya topluluk & ticari migrasyon araçlarını (ör. OpenUpgrade) kullanın.
- Kendi ortamınızda yükseltme testleri yapmak için ayrı bir veritabanı kopyası oluşturun:
  ```bash
  createdb -U odoo odoo_db_migration_test -T odoo_db
  ./odoo-bin -c odoo.conf -d odoo_db_migration_test -u all
  ```
- Migrasyon tamamlandıktan sonra kalite kontrol ve manuel fonksiyonel testler yapmayı unutmayın.

## Sorun Giderme

### PostgreSQL bağlantı hatası:
- PostgreSQL servisinin çalıştığından emin olun: `brew services list | grep postgresql`
- `odoo.conf` dosyasındaki veritabanı bilgilerini kontrol edin

### Port zaten kullanımda:
- `odoo.conf` dosyasında `http_port` değerini değiştirin (örn: 8070)

### Modül yükleme hatası:
- Log dosyasını kontrol edin: `tail -f odoo.log`
- Gerekli bağımlılıkların yüklü olduğundan emin olun

## Konfigürasyon Dosyası

`odoo.conf` dosyası proje kök dizininde bulunur. Geliştirme için uygun ayarlar içerir:
- `dev_mode`: Otomatik yeniden yükleme, QWeb debug, XML debug
- `log_level`: info seviyesinde loglama
- `addons_path`: Odoo ve özel addon'ların yolları

