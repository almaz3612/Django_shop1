#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --noinput
python manage.py shell -c "from catalog.models import Product, Category; Product.objects.filter(slug='duhi-horoshie').delete(); Category.objects.filter(slug='duhi').delete()"
python manage.py loaddata demo_data
