# FastAPI Clean Starter

قالب باك-إند جاهز وقابل لإعادة الاستخدام بـ **FastAPI** و**Pydantic V2+** — مصمم ليختصر عليك ساعات الإعداد المتكرر، يفرض فصل الطبقات من اليوم الأول، ويخليك تبدأ بميزة حقيقية بدل ما تضيع بأسلاك التأسيس.

## ليش هذا القالب؟ (المشكلة ← الحل)
- **فوضى الـ Endpoints:** منطق العمل يبقى داخل `app/services`، والـ routers تبقى نحيفة وواضحة.
- **أخطاء تسرّب التفاصيل:** معالج أخطاء عام في `app/core/exceptions.py` يرجّع `500` منضبط بدون كشف تفاصيل داخلية.
- **إعدادات متفرقة:** إدارة المتغيرات عبر `.env.example` مع عزل `.env` و`.venv` عن Git[cite: 1, 2].
- **اختبارات من البداية:** جاهزية فورية مع `pytest` و`TestClient` عبر `tests/test_health.py`[cite: 6, 7].

## البنية المعمارية
- `app/main.py`: نقطة تجميع التطبيق وتسجيل الـ routers والمعالجات.
- `app/core`: الإعدادات (`config.py`) ومعالجة الأخطاء العامة (`exceptions.py`).
- `app/api/v1/endpoints`: مسارات الـ API (مثل `health.py`).
- `app/schemas`: عقود الإدخال والاستجابة بـ Pydantic V2+.
- `app/services`: منطق العمل القابل لإعادة الاستخدام والاختبار.

## التشغيل على ويندوز (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload