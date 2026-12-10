# Projet ERP E-Commerce intelligent (Odoo 19 + n8n)

Boutique en ligne d'électronique avec chatbot IA et relance des paniers abandonnés.

## Équipe
Imen Saied (cheffe), Emna Warteni, Dorra Mani, Senda Slimen, Maha Glai, Siwar Belhaj Ali

## Prérequis
Docker Desktop, Git, VS Code.

## Lancer le projet
```
git clone https://github.com/imensaied13-blip/projet-erp-ecommerce.git
cd projet-erp-ecommerce
docker compose up -d
```
Vérifier avec `docker ps` : db, odoo et n8n doivent être Up.

## Accès
- Odoo : http://localhost:8069
- n8n : http://localhost:5678

## Initialiser Odoo
Master Password `master_password_123`, base `db_projet`, e-mail et mot de passe au choix (à noter), pays Tunisie, sans données de démo. Installer Ventes, Facturation, Stock, Site Web, eCommerce.

## Connecter n8n à Odoo
Credentials, Odoo API : Site URL `http://odoo:8069`, base `db_projet`, utilisateur et mot de passe Odoo (ou clé API).

## Workflows
Importer les fichiers du dossier `workflows/` dans n8n (menu, Import from file), puis choisir ses propres credentials (Odoo, Gemini, SMTP). Les clés API ne sont pas dans le dépôt.

## Module custom
`custom_addons/loyalty_custom` (fidélité client). Après modification : `docker compose restart odoo`, puis mettre à jour l'application dans Odoo.

## Travail en équipe
Une branche par tâche (`feature/...`), Pull Request vers `main`, validée par la cheffe d'équipe.