@"
#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
"@ -replace "`r`n", "`n" | Set-Content -NoNewline -Encoding Ascii build.sh

git add build.sh
git update-index --chmod=+x build.sh