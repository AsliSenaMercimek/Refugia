# Roadmap & Issues

Development is tracked across 6 milestones (`M0`–`M5`) and 25 sequential issues.

---

## M0 Kurulum

### #1 — Repo iskeleti ve ortam
- **Etiket:** `setup`
- **Görevler:**
  - Proje klasör yapısını (`src/refugia`, `configs`, `scripts`, `notebooks`, `tests`, `docs`, `data`, `outputs`, `app`) oluşturmak
  - `pyproject.toml`, `Makefile`, `.gitignore`, `.env.example` ve `LICENSE` dosyalarını eklemek
  - Paket ve geliştirme bağımlılıklarını kurup `make test` ile doğrulamak
- **Kabul kriteri:** `make test` hatasız çalışır

### #2 — Config sistemi
- **Etiket:** `setup`
- **Görevler:**
  - `configs/config.yaml` ve `configs/species.yaml` şablonlarını oluşturmak
  - `src/refugia/config.py` içinde YAML okuma ve zorunlu alan/tip doğrulamasını yazmak
  - `tests/test_config.py` içinde geçerli, eksik alanlı ve hatalı tipli config testlerini eklemek
- **Kabul kriteri:** tür, çözünürlük, SSP listesi config'den gelir

### #3 — CI ve kod kalitesi (ruff + pytest, Actions)
- **Etiket:** `setup`
- **Görevler:**
  - `pyproject.toml` içinde `ruff` ve `pytest` ayarlarını tanımlamak
  - `.github/workflows/ci.yml` iş akışını Python 3.11 üzerinde `ruff check` ve `pytest` çalıştıracak şekilde yapılandırmak
  - Push ve pull request olaylarında CI'ın otomatik tetiklendiğini doğrulamak
- **Kabul kriteri:** push'ta otomatik çalışır

---

## M1 Tür seçimi ve veri

### #4 — Aday tür taraması (3-5 endemik tür; GBIF kayıt sayısı, dağılım, yıl aralığı)
- **Etiket:** `data`
- **Görevler:**
  - Türkiye'ye endemik 3–5 aday tür belirleyip `configs/species.yaml` dosyasına kaydetmek
  - `notebooks/01_species_selection.ipynb` içinde GBIF kayıt sayısı, coğrafi dağılım ve yıl aralığını incelemek
  - Kullanıcıyla birlikte hedef türü seçip gerekçesini notebook'a yazmak
- **Kabul kriteri:** seçim gerekçesi `01_species_selection.ipynb`'de, ~100+ temiz kayıt hedefi

### #5 — GBIF indirme betiği
- **Etiket:** `data`
- **Görevler:**
  - `src/refugia/gbif.py` içinde `pygbif` kullanarak gözlem indirme fonksiyonlarını yazmak
  - `scripts/01_fetch_gbif.py` betiğini config'den tür bilgisini okuyacak şekilde tamamlamak
  - Ham gözlem dosyasını, kaynak/tarih bilgisini ve GBIF DOI kaydını `data/raw/gbif/` altına kaydetmek
- **Kabul kriteri:** ham veri ve DOI `data/raw/gbif/` altında

### #6 — Türkiye sınırı (kaynak ve lisans kontrolü)
- **Etiket:** `data`
- **Görevler:**
  - Natural Earth, geoBoundaries ve GADM kaynaklarının çözünürlük ve lisans koşullarını karşılaştırmak
  - Seçilen kaynağı ve lisans/atıf bilgisini `docs/data_sources.md` içine işlemek
  - Türkiye sınırını `data/raw/boundaries/` altında tek bir GeoPackage veya GeoJSON dosyası olarak hazırlamak
- **Kabul kriteri:** tek GeoPackage/GeoJSON

### #7 — WorldClim indirme ve kırpma (bugün + seçilen CMIP6)
- **Etiket:** `data`
- **Görevler:**
  - WorldClim 2.1 üzerinde hedef çözünürlük için mevcut GCM × SSP kombinasyonlarını kontrol edip `configs/config.yaml` dosyasını güncellemek
  - `src/refugia/climate.py` ve `scripts/03_prepare_climate.py` ile bugünkü (1970–2000) ve CMIP6 gelecek katmanlarını indirmek
  - Tüm rasterları Türkiye sınırına göre kırpıp aynı CRS ve çözünürlüğe hizalamak
- **Kabul kriteri:** tüm katmanlar aynı CRS ve çözünürlükte

---

## M2 Temizlik ve keşif

### #8 — Gözlem temizliği (eksik/şüpheli koordinat, tekrar, belirsizlik yarıçapı, yıl)
- **Etiket:** `cleaning`
- **Görevler:**
  - `src/refugia/cleaning.py` içinde eksik/geçersiz koordinat, tekrar, yüksek belirsizlik yarıçapı ve yıl filtrelerini uygulamak
  - `scripts/02_clean_occurrences.py` üzerinden her filtre adımında elenen kayıt sayısını raporlamak
  - `tests/test_cleaning.py` birim testlerini yazmak
- **Kabul kriteri:** her adımda elenen kayıt sayısı raporlanır

### #9 — Mekânsal thinning
- **Etiket:** `cleaning`
- **Görevler:**
  - `src/refugia/cleaning.py` içinde mesafe tabanlı mekânsal thinning fonksiyonunu uygulamak
  - Thinning mesafesini config'den okuyup `scripts/02_clean_occurrences.py` akışına bağlamak
  - Thinning öncesi ve sonrası gözlem dağılımını gösteren karşılaştırma haritası üretmek
- **Kabul kriteri:** öncesi/sonrası harita

### #10 — EDA notebook'u
- **Etiket:** `eda`
- **Görevler:**
  - `notebooks/02_eda_occurrences.ipynb` içinde temizlenmiş gözlemlerin mekânsal ve zamansal dağılımını incelemek
  - Gözlem noktalarına karşılık gelen bugünkü biyoklimatik değişken değerlerini çıkarıp özetlemek
  - Türün iklim zarfını (sıcaklık–yağış ilişkileri ve dağılım grafikleri) görselleştirmek
- **Kabul kriteri:** türün iklim zarfı görselleştirilmiş

### #11 — Değişken seçimi (korelasyon, VIF, 5-8 değişken)
- **Etiket:** `features`
- **Görevler:**
  - `src/refugia/features.py` içinde korelasyon matrisi ve VIF hesaplama fonksiyonlarını yazmak
  - Yüksek eşdoğrusallıklı değişkenleri eleyerek ekolojik açıdan anlamlı 5–8 biyoklimatik değişken seçmek
  - Seçim gerekçesini `docs/methodology.md` içine yazmak ve `tests/test_features.py` testlerini eklemek
- **Kabul kriteri:** gerekçe `methodology.md`'de

---

## M3 Modelleme

### #12 — Arka plan noktaları (rastgele ve hedef-grup)
- **Etiket:** `modeling`
- **Görevler:**
  - `src/refugia/background.py` içinde rastgele arka plan noktası örneklemesini uygulamak
  - Gözlem yanlılığını azaltmak için hedef-grup (target-group) arka plan noktası örneklemesini eklemek
  - İki yöntemin dağılımını karşılaştırılabilir biçimde kaydetmek
- **Kabul kriteri:** iki yöntem karşılaştırılabilir

### #13 — Model veri seti oluşturma
- **Etiket:** `modeling`
- **Görevler:**
  - Varlık (presence) ve arka plan noktaları için seçilen biyoklimatik değişkenleri rasterlardan çıkarmak
  - `scripts/04_build_dataset.py` ile temizlenmiş model girdisini tek bir tablo halinde `data/processed/` altına kaydetmek
  - Eksik değer ve sınıf dengesi kontrollerini doğrulamak
- **Kabul kriteri:** `data/processed/` altında tek tablo

### #14 — Mekânsal blok CV
- **Etiket:** `validation`
- **Görevler:**
  - `src/refugia/validation.py` içinde mekânsal blok katmanlama (spatial block CV) fonksiyonunu yazmak
  - Katman sayısını ve seed değerini config'den okumak
  - `tests/test_validation.py` içinde test koordinatlarının eğitim koordinatlarıyla çakışmadığını doğrulayan test yazmak
- **Kabul kriteri:** test koordinatları eğitimle çakışmaz (test yazılmış)

### #15 — Baz modeller (lojistik, RF, XGBoost)
- **Etiket:** `modeling`
- **Görevler:**
  - `src/refugia/models.py` içinde Lojistik Regresyon, Random Forest ve XGBoost modellerini tanımlamak
  - `scripts/05_train_models.py` ile modelleri mekânsal blok CV üzerinde eğitip değerlendirmek
  - Her model için AUC, TSS ve Boyce indeksi sonuçlarını özet tablo olarak `outputs/tables/` altına kaydetmek
- **Kabul kriteri:** AUC, TSS, Boyce tablosu

### #16 — Hiperparametre ve ensemble
- **Etiket:** `modeling`
- **Görevler:**
  - Mekânsal blok CV içinde temel hiperparametre ayarlaması yapmak
  - `src/refugia/models.py` içinde ağırlıklı/ortalama ensemble modelini oluşturmak
  - Ensemble performansını tekil baz modellerle karşılaştırıp sonucu raporlamak
- **Kabul kriteri:** ensemble tek modelden iyi mi, sonuç raporlanır

### #17 — Model yorumlama (önem, kısmi bağımlılık)
- **Etiket:** `modeling`
- **Görevler:**
  - `src/refugia/viz.py` ve `notebooks/03_model_diagnostics.ipynb` içinde değişken önem sıralamalarını hesaplamak
  - Seçilen biyoklimatik değişkenler için kısmi bağımlılık (partial dependence) eğrilerini çizmek
  - Türün en duyarlı olduğu iklim koşullarını yorumlamak
- **Kabul kriteri:** türün duyarlı olduğu iklim koşulu cevaplanır

---

## M4 Gelecek projeksiyonu

### #18 — Senaryo projeksiyonu (en az 3 GCM x 2-3 SSP, iki dönem)
- **Etiket:** `projection`
- **Görevler:**
  - `src/refugia/projection.py` içinde senaryo bazlı raster tahmin fonksiyonunu yazmak
  - `scripts/06_project_future.py` ile en az 3 GCM × 2–3 SSP × 2 dönem (`2041-2060`, `2061-2080`) kombinasyonu için uygunluk haritaları üretmek
  - Çıktı rasterlarını tutarlı adlandırma ile `outputs/maps/` altına kaydetmek
- **Kabul kriteri:** her kombinasyon için uygunluk haritası

### #19 — Ekstrapolasyon analizi
- **Etiket:** `projection`
- **Görevler:**
  - `src/refugia/projection.py` içinde gelecek iklimin eğitim aralığı dışına çıktığı pikselleri (MESS / aralık dışı kontrol) tespit etmek
  - Her gelecek senaryo için ekstrapolasyon maskesi üretmek
  - Projeksiyon haritalarında ekstrapolasyon bölgelerini maske veya tarama (hatch) ile göstermek
- **Kabul kriteri:** haritalarda maske/hatch ile gösterilir

### #20 — Eşik ve alan değişimi (kazanılan/kaybedilen/kararlı km2)
- **Etiket:** `projection`
- **Görevler:**
  - Sürekli uygunluk haritalarını ikili (uygun/uygun değil) haritalara dönüştürmek için eşik yöntemini uygulamak
  - `src/refugia/priority.py` içinde eşit alan projeksiyonu kullanarak kazanılan, kaybedilen ve kararlı alanı (km²) hesaplamak
  - GCM'ler arası belirsizlik aralığı ve yüzde değişim tablosunu `outputs/tables/` altına kaydetmek
- **Kabul kriteri:** tablo + yüzde değişim, belirsizlik aralığıyla

### #21 — Kararlı alan (refugia) analizi + korunan alan kesişimi
- **Etiket:** `priority`
- **Görevler:**
  - Bugün ve gelecek senaryolarında tutarlı biçimde uygun kalan kararlı alanları (refugia) haritalamak
  - Korunan alan kaynağını (WDPA veya alternatif ulusal kaynak) lisans ve atıf koşullarıyla doğrulayıp yerel olarak kullanmak (ham WDPA repoya eklenmez)
  - Refugia alanlarını korunan alanlarla kesiştirerek öncelikli koruma alanları haritası üretmek
- **Kabul kriteri:** öncelikli koruma alanları haritası; korunan alan kaynağı ayrıca doğrulanır

---

## M5 Çıktı ve yayın

### #22 — Nihai haritalar ve grafikler
- **Etiket:** `viz`
- **Görevler:**
  - `src/refugia/viz.py`, `scripts/08_make_report.py` ve `notebooks/04_results_maps.ipynb` ile nihai harita ve grafikleri üretmek
  - Tüm haritalarda tutarlı renk skalası, başlık, ölçek/lejant ve veri kaynak notu kullanmak
  - Çıktıları `outputs/maps/` altına yüksek çözünürlükte kaydetmek
- **Kabul kriteri:** tutarlı renk skalası, başlık, kaynak notu

### #23 — Streamlit/Folium harita
- **Etiket:** `app`
- **Görevler:**
  - `app/streamlit_app.py` içinde Folium tabanlı etkileşimli katman görünümü (bugün, gelecek senaryoları, refugia) oluşturmak
  - Senaryo ve dönem seçici kontroller eklemek
  - Uygulamanın yerelde hatasız açıldığını doğrulamak
- **Kabul kriteri:** yerelde çalışır

### #24 — Dokümantasyon son hali
- **Etiket:** `docs`
- **Görevler:**
  - `README.md` içindeki sonuç, harita ve hedef tür bölümlerini gerçek çıktılarla güncellemek
  - `docs/methodology.md`, `docs/data_sources.md` (GBIF DOI ve atıflar dahil) ve `docs/limitations.md` dosyalarını tamamlamak
  - Baştan sona çalıştırma adımlarını doğrulamak
- **Kabul kriteri:** yabancı biri projeyi baştan çalıştırabilir

### #25 — Test ve temizlik
- **Etiket:** `qa`
- **Görevler:**
  - Tüm birim testlerin ve `ruff` kontrollerinin geçtiğini doğrulamak
  - Kullanılmayan geçici dosya, kod parçası veya sert kodlanmış parametre kalmadığını kontrol etmek
  - GitHub Actions CI hattının yeşil olduğunu teyit etmek
- **Kabul kriteri:** CI yeşil
