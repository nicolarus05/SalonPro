# PyMySQL como driver MySQL para desarrollo en Windows.
# Se activa tanto para manage.py como para wsgi.py/gunicorn.
try:
    import pymysql
    pymysql.install_as_MySQLdb()
except ImportError:
    pass
