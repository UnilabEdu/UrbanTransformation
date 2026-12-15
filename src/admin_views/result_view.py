from flask_admin.form import ImageUploadField, FileUploadField
from flask_admin.model.form import InlineFormAdmin
from flask import current_app
from markupsafe import Markup
from wtforms import SelectField
from uuid import uuid4
import os

from src.admin_views.base import SecureModelView
from src.config import Config
from src.models import ResultTranslation, TimelineTranslation, Timeline, TypologyTranslation


class TypologyTranslationInline(InlineFormAdmin):
    form_overrides = {
        'lang': SelectField
    }
    form_args = {
        'lang': {
            'label': 'Language',
            'choices': [(l, l) for l in Config.SUPPORTED_LANGS],
        },
    }

class TypologyView(SecureModelView):

    column_list = ['id', 'timeline', 'name', 'img']

    form_overrides = {
        "img": ImageUploadField,
    }

    form_args = {
        "img": {
            "base_path": lambda: current_app.config["UPLOAD_PATH"],
            "relative_path": "images/",
            "namegen": lambda obj, file: f"{uuid4().hex}{os.path.splitext(file.filename)[1]}"
        },
    }

    column_formatters = {
        'name': lambda v, c, m, n: m.translations[0].name if m.translations else '',
        'img': lambda v, c, m, n: Markup(f'<img src="/static/{m.img}" width="100">'),
    }

    inline_models = [TypologyTranslationInline(TypologyTranslation),]

class TimelineTranslationInline(InlineFormAdmin):
    form_overrides = {
        'lang': SelectField
    }
    form_args = {
        'lang': {
            'label': 'Language',
            'choices': [(l, l) for l in Config.SUPPORTED_LANGS],
        },
        'description': {
            'description': 'რომ დავლინკოთ ტიპოლოგია გამოიყენეთ ეს ფორმატი [[ typology_id | text ]], მაგალითად [[ 1 | ტიპოლოგია ]]'
        }
    }


class TimelineInline(InlineFormAdmin):
    form_overrides = {
        "img": ImageUploadField,
    }

    form_args = {
        "img": {
            "base_path": lambda: current_app.config["UPLOAD_PATH"],
            "relative_path": "images/",
            "namegen": lambda obj, file: f"{uuid4().hex}{os.path.splitext(file.filename)[1]}"
        },
    }

    column_formatters = {'img': lambda v, c, m, n: Markup(f'<img src="/static/{m.img}" width="100">'),}

    inline_models = [TimelineTranslationInline(TimelineTranslation),]

class TimelineView(SecureModelView):
    form_overrides = {
        "img": ImageUploadField,
    }

    form_excluded_columns = ['typologies']

    form_args = {
        "img": {
            "base_path": lambda: current_app.config["UPLOAD_PATH"],
            "relative_path": "images/",
            "namegen": lambda obj, file: f"{uuid4().hex}{os.path.splitext(file.filename)[1]}"
        },
    }

    column_formatters = {'img': lambda v,c, m, n: Markup(f'<img src="/static/{m.img}" width="100">'), }

    inline_models = [TimelineTranslationInline(TimelineTranslation), ]

class ResultTranslationInline(InlineFormAdmin):
    form_overrides = {
        'lang': SelectField
    }
    form_args = {
        'lang': {
            'label': 'Language',
            'choices': [(l, l) for l in Config.SUPPORTED_LANGS],
        }
    }

class ResultView(SecureModelView):
    column_list = {'name'}
    column_formatters = {
        'name': lambda v, c, m, n: ', '.join( t.nav_title for t in m.translations if t.nav_title ) or 'Nav title was not provided'
    }
    form_excluded_columns = ['timelines']

    form_overrides = {
        'pdf': FileUploadField,
    }

    form_args = {
        'pdf': {
            "base_path": lambda: current_app.config["UPLOAD_PATH"],
            "relative_path": "pdf/",
            "namegen": lambda obj, file: f"{uuid4().hex}{os.path.splitext(file.filename)[1]}"
        }
    }

    #inline_models = [ResultTranslationInline(ResultTranslation),TimelineInline(Timeline),]
    inline_models = [ResultTranslationInline(ResultTranslation)]
