#!/usr/bin/env python
import os  # Accès aux variables d'environnement du système
import sys  # Accès aux arguments de la ligne de commande


def main():  # Point d'entrée principal de l'utilitaire en ligne de commande
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')  # Définit le module de settings par défaut
    from django.core.management import execute_from_command_line  # Importe l'exécuteur de commandes Django
    execute_from_command_line(sys.argv)  # Exécute la commande passée en argument (runserver, migrate, etc.)


if __name__ == '__main__':  # Vérifie que le script est lancé directement (et non importé)
    main()  # Appelle la fonction principale
