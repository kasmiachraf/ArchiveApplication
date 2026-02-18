# Guide d'Installation - Gestion des Archives

## Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

## Installation

### 1. Cloner ou télécharger le projet

```bash
# Si vous utilisez git
git clone <url-du-projet>
cd archive_manager

# Ou télécharger manuellement et extraire le dossier
```

### 2. Créer un environnement virtuel (recommandé)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

**Dépendances installées:**
- `customtkinter` - Interface graphique moderne
- `Pillow` - Traitement d'images
- `openpyxl` - Export en Excel
- `reportlab` - Export en PDF
- `python-dateutil` - Gestion des dates

### 4. Lancer l'application

```bash
python archive_manager.py
```

## Utilisation

### Interface Principale

L'application est composée de trois sections principales:

#### 1. **Tableau de Bord**
- Affiche les statistiques principales
- Nombre total d'archives
- Archives expirant dans 30 jours
- Archives expirées
- Statistiques par département

#### 2. **Gestion des Archives**
- Ajouter une nouvelle archive
- Modifier une archive existante
- Supprimer une archive
- Afficher toutes les archives dans un tableau

#### 3. **Recherche et Filtrage**
- Rechercher une archive par description, département, service ou responsable
- Résultats en temps réel

### Ajouter une Archive

1. Cliquez sur **"➕ Ajouter Archive"** dans le menu
2. Remplissez le formulaire avec les informations:
   - **Date Archivage** (format: YYYY-MM-DD)
   - **Date Péremption** (format: YYYY-MM-DD)
   - **Description** (obligatoire)
   - **Département** (obligatoire)
   - **Service**
   - **Emplacement** (Rayon, Armoire, Boite, etc.)
   - **Responsable**
   - **Type Document** (Contrat, Facture, etc.)
   - **Statut** (actif, archivé, expiré)
   - **Commentaires**
3. Cliquez sur **"Enregistrer"**

### Modifier une Archive

1. Allez dans **"📋 Archives"**
2. Trouvez l'archive à modifier dans le tableau
3. Cliquez sur le bouton **"✎"** (éditer)
4. Modifiez les informations
5. Cliquez sur **"Enregistrer"**

### Supprimer une Archive

1. Allez dans **"📋 Archives"**
2. Trouvez l'archive à supprimer
3. Cliquez sur le bouton **"✕"** (supprimer)
4. Confirmez la suppression

### Exporter les Données

#### Export en Excel
1. Cliquez sur **"📊 Exporter Excel"** dans le menu
2. Choisissez l'emplacement et le nom du fichier
3. Les données seront exportées dans un fichier Excel formaté

#### Export en PDF
1. Cliquez sur **"📄 Exporter PDF"** dans le menu
2. Choisissez l'emplacement et le nom du fichier
3. Les données seront exportées dans un rapport PDF

## Structure de la Base de Données

### Table: archives

| Colonne | Type | Description |
|---------|------|-------------|
| id | INTEGER | Identifiant unique (clé primaire) |
| date_archivage | DATE | Date d'archivage du document |
| date_peremption | DATE | Date d'expiration du document |
| description | TEXT | Description de l'archive |
| departement | TEXT | Département responsable |
| service | TEXT | Service responsable |
| emplacement | TEXT | Localisation physique |
| responsable | TEXT | Personne responsable |
| type_document | TEXT | Type de document |
| statut | TEXT | État de l'archive (actif/archivé/expiré) |
| commentaires | TEXT | Notes supplémentaires |
| date_creation | TIMESTAMP | Date de création de l'enregistrement |
| date_modification | TIMESTAMP | Date de dernière modification |

## Fichiers du Projet

```
archive_manager/
├── archive_manager.py      # Application principale (interface GUI)
├── database.py             # Couche d'accès à la base de données
├── export_utils.py         # Utilitaires pour l'export Excel/PDF
├── archives.db             # Base de données SQLite (créée automatiquement)
├── requirements.txt        # Dépendances Python
└── INSTALLATION.md         # Ce fichier
```

## Dépannage

### Erreur: "No module named 'customtkinter'"
**Solution:** Installez les dépendances manquantes
```bash
pip install -r requirements.txt
```

### Erreur: "Permission denied" (Linux/Mac)
**Solution:** Donnez les permissions d'exécution
```bash
chmod +x archive_manager.py
```

### La base de données est corrompue
**Solution:** Supprimez simplement le fichier `archives.db` et relancez l'application
```bash
rm archives.db
python archive_manager.py
```

### Problème avec les dates
- Utilisez toujours le format: **YYYY-MM-DD** (ex: 2024-01-15)

## Notifications d'Expiration

L'application affiche automatiquement:
- Les archives expirant dans les 30 prochains jours (en orange)
- Les archives déjà expirées (en rouge)

Les alertes de péremption s'affichent sur le tableau de bord.

## Conseils d'Utilisation

1. **Mises à jour régulières**: Mettez à jour le statut des archives régulièrement
2. **Sauvegarde**: Sauvegardez régulièrement le fichier `archives.db`
3. **Export**: Exportez régulièrement en PDF ou Excel pour garder des archives
4. **Recherche**: Utilisez la barre de recherche pour trouver rapidement une archive

## Support

Pour toute question ou problème, consultez les commentaires dans le code source.

## Licence

Ce projet est open-source et peut être utilisé librement.
