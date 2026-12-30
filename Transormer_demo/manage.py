#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import pymysql
pymysql.install_as_MySQLdb()

import os
import sys
import webbrowser


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'news_project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # 无参数时默认启动服务器
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
        sys.argv.append('0.0.0.0:8000')
        webbrowser.open('http://127.0.0.1:8000')
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
