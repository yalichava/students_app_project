# students_app — სტუდენტების რეგისტრაცია

Django პროექტი SQLite მონაცემთა ბაზით, ქართულენოვანი ფორმით და წარმატების გვერდით.

## გაშვება VS Code-ში

საჭიროა Python 3.10 ან უფრო ახალი. გახსენით პროექტის საქაღალდე, სადაც `manage.py` მდებარეობს, და გახსენით Terminal.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

ბრაუზერში გახსენით http://127.0.0.1:8000/ . ფორმის შევსების შემდეგ დააჭირეთ „რეგისტრაცია“. წარმატების შემთხვევაში მონაცემები შეინახება და გაიხსნება `/success/`.

## სტრუქტურა

- `config/` — პროექტის პარამეტრები და მთავარი URL-ები.
- `students_app/models.py` — Student მოდელი და ასაკის ვალიდატორები.
- `students_app/forms.py` — ModelForm და Widgets.
- `students_app/views.py` — GET/POST დამუშავება და წარმატების გვერდი.
- `students_app/urls.py` — აპლიკაციის URL-ები.
- `students_app/templates/students_app/` — HTML შაბლონები.
- `students_app/static/students_app/style.css` — CSS.
- `students_app/migrations/` — საწყისი მიგრაცია.
- `students_app/tests.py` — ფორმისა და რეგისტრაციის ტესტები.

ყველა ველი სავალდებულოა. ასაკი მოწმდება როგორც HTML-ში, ისე Django-ს სერვერზე (16–60 ჩათვლით). `migrate` ქმნის `db.sqlite3` ფაილს.

ტესტების გასაშვებად გამოიყენეთ იმავე Python-ით `manage.py test`.

ადმინისტრირების გვერდისთვის შექმენით მომხმარებელი `manage.py createsuperuser` ბრძანებით და გახსენით `/admin/`. პარამეტრები განკუთვნილია ლოკალური სასწავლო გარემოსთვის.
