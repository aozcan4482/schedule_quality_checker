# 06 — Ortak kurulum (sıfırdan)

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: **her üyenin bilgisayarını projede çalışacak hâle getirmek**. Burada herkes için
ortak olan adımlar vardır; modüle özel ek kurulumlar üyenin kendi dosyasındadır.

Üyeye yol gösterirken:

- Önce işletim sistemini sor (Windows ya da macOS) ve yalnızca o sistemin adımlarını ver.
- Her adımda tek bir işlem yaptır, sonra adımın "Kontrol" komutunu çalıştırt ve çıktıyı iste.
  Çıktı beklenen gibi değilse sonraki adıma geçme.
- Zaten kurulu olanı yeniden kurdurma: önce kontrol komutunu çalıştırt.
- Komutlar Windows'ta **PowerShell**'de, macOS'te **Terminal**'de çalışır.
- Git, GitHub Desktop ve Python zaten kuruluysa (kontrol komutları sürüm numarası yazıyorsa) doğrudan
  bölüm 2'ye geç. Sanal ortam (`.venv`) ise bu repo için ayrıca kurulur (bölüm 3).

## 1. Git ve GitHub Desktop

1. GitHub hesabı: üyenin hesabı repoya (`aozcan4482/schedule_quality_checker`) eklenmiş olmalı.
   Eklenmemişse Arda Özcan'dan davet istenir.
2. GitHub Desktop'ı `https://desktop.github.com` adresinden kur ve GitHub hesabıyla giriş yap.
3. Git'i kur: Windows'ta `https://git-scm.com/download/win` (varsayılan seçeneklerle);
   macOS'te Terminal'e `git --version` yazılır, kurulu değilse sistem kurmayı önerir.
4. Kontrol: `git --version` bir sürüm numarası yazar.
5. Kimlik ayarı (GitHub Desktop → File → Options → Git): ad olarak üyenin adı soyadı, e-posta olarak
   GitHub hesabındaki e-posta. Commit'lerin üyeye sayılması buna bağlıdır.
   Kontrol: `git config --global user.name` ve `git config --global user.email`.

## 2. Repoyu klonlama

1. GitHub Desktop → File → Clone repository → `aozcan4482/schedule_quality_checker`.
2. Yerel yol: Windows'ta `Belgeler\GitHub\schedule_quality_checker`, macOS'te
   `~/Documents/GitHub/schedule_quality_checker`. Yol içinde OneDrive, iCloud gibi eşitlenen bir klasör olmasın.
3. Kontrol: GitHub Desktop'ta Current repository `schedule_quality_checker`, Current branch `main` görünür.
4. Terminali repo klasöründe aç: GitHub Desktop → Repository → Open in Command Prompt / Terminal.
   Bundan sonraki bütün komutlar bu klasörde (repo kökünde) çalışır.

Daha önce klonladıysan (bu kural setinden önce): Current branch → `main` → **Fetch origin** → **Pull origin**.
Eski kişisel branch'te (`burak`, `ardac`) çalışmaya devam etme; `04` bölüm 1.

## 3. Python

1. Python 3.12'yi `https://www.python.org/downloads/` adresinden kur (3.11 de olur).
   Windows'ta kurulumun ilk ekranında **"Add python.exe to PATH"** kutusu işaretlenir.
2. Kontrol: Windows'ta `py -3.12 --version`, macOS'te `python3.12 --version` → `Python 3.12.x`.
3. Sanal ortam (repo kökünde, bir kez):
   - Windows: `py -3.12 -m venv .venv`
   - macOS: `python3.12 -m venv .venv`
4. Sanal ortamı etkinleştir (**her yeni terminalde**):
   - Windows: `.venv\Scripts\Activate.ps1`
     ("running scripts is disabled" hatası gelirse bir kez: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`)
   - macOS: `source .venv/bin/activate`
   - Kontrol: satırın başında `(.venv)` görünür.
5. Bağımlılıklar: `python -m pip install --upgrade pip` ve ardından `python -m pip install -e ".[dev]"`.
   Bu komut "does not appear to be a Python project" hatası veriyorsa `pyproject.toml` henüz `main`'de
   değildir (Arda Çiftçi'nin ACI-0 görevi). O zamana kadar:
   `python -m pip install rdflib pyshacl openpyxl "pytest>=8"`.
6. Kontrol: `python -c "import rdflib, pyshacl, openpyxl; print('ok')"` → `ok`.
7. Kontrol: `python -m pytest -q` → son satır `passed` ile biter, `failed` yoktur
   (28 Kasım'da `main`'de beklenen: 88 passed; yaklaşık bir dakika sürer).

`.venv/` klasörü repoya girmez; `.gitignore`'dadır (ACI-0 gelene kadar GitHub Desktop'ta görünürse işaretini kaldır).

## 4. Editör

Visual Studio Code önerilir (`https://code.visualstudio.com`), Python eklentisiyle. Açılış:
GitHub Desktop → Repository → Open in Visual Studio Code. Sağ altta yorumlayıcı olarak `.venv` seçilir.
Başka bir editör de olur; kural yoktur.

## 5. Excel

Raporu ve şablonu açmak için Microsoft Excel ya da LibreOffice Calc. Testler Excel gerektirmez.
Gerçek ya da anonimleştirilmiş bir programla deneme yapılacaksa dosya **repo klasörünün dışında** durur
(ör. `Belgeler\SQC-deneme\`); rapor da oraya yazdırılır: `python -m cli ..\..\SQC-deneme\program.xlsx --out ..\..\SQC-deneme\rapor`.

## 6. Aracı çalıştırma (Faz 2'den sonra)

```
python -m reader.make_template bos_sablon.xlsx      # boş şablon
python -m cli <program.xlsx>                         # tek dosya
python -m cli <klasör>                               # klasör modu
python -m graph.audit tests/data/ornek_program.ttl   # şimdiden çalışır: 12 kontrolün terminal özeti
```

## 7. Kurulum bitti mi

Şu dördü doğruysa kurulum tamamdır ve `05_PIPELINE.md` bölüm 1'e geçilir:

1. GitHub Desktop'ta `schedule_quality_checker` açık ve `main` güncel.
2. `git config user.name` üyenin adını yazıyor.
3. `(.venv)` etkin ve `python -m pytest -q` yeşil.
4. Üyenin dosyasındaki ek kurulum adımları tamam.
