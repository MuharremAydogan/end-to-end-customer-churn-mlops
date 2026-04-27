# Müşteri Kaybı Tahmin Projesi

Bu proje, bankacılık müşteri kaybı (churn) tahmini için veri hattı ve Flask tabanlı bir tahmin uygulaması sağlar. Proje, veri toplamadan model eğitimine ve model değerlendirmesine kadar bir uçtan uca makine öğrenmesi süreci içerir.

## Özellikler

- Veri edinimi, doğrulama ve dönüşümü
- Model eğitimi ve değerlendirmesi
- Flask ile web tabanlı tahmin arayüzü
- Kaydedilmiş model, etiketleyici ve ölçekleyici artifacts çıktıları

## Dosya Yapısı

- `app.py` - Flask uygulaması ve tahmin endpoint'i
- `ModelTrainAndEval.py` - veri pipeline'ını, model eğitimini ve model değerlendirmesini çalıştırır
- `requirements.txt` - proje bağımlılıkları
- `src/` - kaynak kodu
  - `components/` - veri işleme, model eğitimi ve değerlendirme bileşenleri
  - `config/` - konfigürasyon ve şema dosyaları
  - `pipeline/` - veri pipeline akışları
  - `utils/` - yardımcı işlevler
- `artifacts/` - oluşturulan veri ve model artifacts çıktıları
- `templates/index.html` - web arayüzü şablonu
- `Dockerfile` - proje için Docker imajı oluşturur

## Gereksinimler

Python 3.9+ kullanılması önerilir.

```bash
pip install -r requirements.txt
```

`requirements.txt` içeriği:

- pandas
- scikit-learn
- mlflow

## Kullanım

1. Model eğitim ve değerlendirmesi için:

```bash
python ModelTrainAndEval.py
```

Bu komut aşağıdaki adımları çalıştırır:
- Veri edinimi
- Veri doğrulaması
- Veri dönüşümü
- Model eğitimi
- Model değerlendirmesi

Model değerlendirmesi sırasında sonuçlar `mlflow` üzerinden de kaydedilir ve izlenebilir. `mlflow` izleme sunucusu varsayılan olarak `http://127.0.0.1:8080` adresinde çalışır.

2. Web uygulamasını çalıştırmak için:

```bash
python app.py
```

Ardından tarayıcıda `http://127.0.0.1:5000` adresini açarak tahmin arayüzüne erişebilirsiniz.

3. Docker ile çalıştırmak için:

```bash
docker build -t musterikaybi-app .
docker run -p 5000:5000 -p 8080:8080 musterikaybi-app
```

Bu komut Docker içinde Flask uygulamasını ve `mlflow` portunu açar.

## Konfigürasyon

Konfigürasyon dosyaları `src/config/` klasöründe yer alır:

- `config.yml` - veri yolları ve model çıktıları
- `schema.yml` - veri sütunları ve hedef sütun tanımı

Örnek yapı:

```yaml
data_ingestion:
  data_path: "radheshyamkollipara/bank-customer-churn"

# Çıktı artifacts yolları
...
```

## Tahmin Girişi

Flask uygulamasında aşağıdaki girdiler kullanılır:

- CreditScore
- Geography
- Gender
- Age
- Tenure
- Balance
- NumOfProducts
- HasCrCard
- IsActiveMember
- EstimatedSalary
- Complain
- Satisfaction Score
- Card Type
- Point Earned

## artifacts Çıktıları

Üretilen artifactsler `artifacts/` klasöründe saklanır:

- `artifacts/transformed_data/train.csv`
- `artifacts/transformed_data/test.csv`
- `artifacts/transformed_data/le.pkl`
- `artifacts/transformed_data/scaler.pkl`
- `artifacts/model_trainer/model.pkl`
- `artifacts/data_validation/report.json`
- `artifacts/model_evaluation/report.json`

## Notlar

- Web uygulaması, kaydedilmiş model ve ön işleme artifacts çıktılarını kullanarak anlık tahmin yapar.
- Model pipeline çalıştırıldıktan sonra `app.py` ile tahmin arayüzünü kullanabilirsiniz.
