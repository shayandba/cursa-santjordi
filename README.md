# 🏃‍♂️ Cursa de Sant Jordi - Institut Sa Palomera

Aquest projecte és una aplicació web desenvolupada amb **Django** per gestionar la **Cursa de Sant Jordi** organitzada per l'Institut Sa Palomera.

Permet administrar corredors i les seves inscripcions de manera senzilla, ràpida i intuïtiva mitjançant una interfície web amigable.

---

## 📌 Funcionalitats

✅ Gestió de corredors (alta i consulta)

✅ Gestió d'inscripcions

✅ Relació entre corredors i inscripcions

✅ Selecció de categories mitjançant desplegables

✅ Interfície web basada en plantilles HTML

✅ Disseny personalitzat amb CSS

✅ Menú de navegació entre pàgines

✅ Pàgina d'inici informativa

---

## 🛠️ Tecnologies utilitzades

| Tecnologia | Descripció |
|------------|------------|
| Python 3 | Llenguatge de programació |
| Django 6 | Framework web |
| HTML5 | Estructura de les pàgines |
| CSS3 | Estilització de la interfície |
| SQLite | Base de dades |
| Git & GitHub | Control de versions |

---

## 🗂️ Estructura del projecte

```text
cursa_santjordi/
│
├── cursa_santjordi/      # Configuració principal del projecte Django
│
├── gestio/               # Aplicació principal
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── templates/
│   └── static/
│
├── db.sqlite3
├── manage.py
│
└── README.md
```

---

## 🚀 Instal·lació i execució

### 1️⃣ Clonar el repositori

```bash
git clone https://github.com/TEU_USUARI/cursa-santjordi.git
```

### 2️⃣ Entrar a la carpeta del projecte

```bash
cd cursa-santjordi
```

### 3️⃣ Crear un entorn virtual (opcional però recomanat)

```bash
python -m venv venv
```

Activar-lo:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 4️⃣ Instal·lar Django

```bash
pip install django
```

### 5️⃣ Aplicar migracions

```bash
python manage.py migrate
```

### 6️⃣ Executar el servidor

```bash
python manage.py runserver
```

### 7️⃣ Obrir al navegador

```text
http://127.0.0.1:8000/
```

---

## 📸 Captures de pantalla

### 🏠 Pàgina d'inici

<img width="1450" height="842" alt="image" src="https://github.com/user-attachments/assets/beeef3bd-5287-4f0c-b647-29b7be29e024" />


### 👥 Llista de corredors

<img width="1268" height="737" alt="image" src="https://github.com/user-attachments/assets/07463305-b9de-4fde-aad8-3117ca7e7a90" />


### ➕ Formulari de corredor

<img width="1097" height="737" alt="image" src="https://github.com/user-attachments/assets/feecdfd4-3db2-4a98-b5c9-e64985eb9edd" />


### 📝 Llista d'inscripcions

<img width="1102" height="716" alt="image" src="https://github.com/user-attachments/assets/9f543544-977b-4d9a-9f48-7d526f381f23" />


### 📋 Formulari d'inscripció

<img width="1221" height="688" alt="image" src="https://github.com/user-attachments/assets/1925c542-9033-49b9-9a6b-c73f56f16713" />


---

## 🎯 Objectiu del projecte

Aquest projecte s'ha desenvolupat amb finalitats educatives per practicar:

- Desenvolupament web amb Django
- Modelatge de dades
- Formularis i validacions
- Sistema de plantilles
- Gestió de bases de dades
- Organització d'aplicacions web

---

## 👨‍💻 Autor

**Shayan**

Projecte desenvolupat per a l'Institut Sa Palomera com a pràctica de desenvolupament web amb Django.

---

## 📄 Llicència

Aquest projecte té finalitats educatives i acadèmiques.
