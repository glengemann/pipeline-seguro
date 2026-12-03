# Configuracion de la aplicacion  —  DEMO DELIBERADAMENTE VULNERABLE
# Uso EXCLUSIVO para el laboratorio de CI/CD seguro. No usar en real.
#
# MALA PRACTICA (a proposito): secretos escritos a fuego en el codigo.
# En un proyecto real vendrian de un gestor de secretos, nunca del repositorio.

import os

STRIPE_API_KEY = os.environ.get("STRIPE_API_KEY")
DB_PASSWORD = os.environ.get("DB_PASSWORD")

DEBUG = True
