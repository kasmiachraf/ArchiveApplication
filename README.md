# Gestion des Archives - Application de Bureau

Une application Python complète et professionnelle pour gérer les archives d'une entreprise avec interface graphique moderne, base de données SQLite et export en Excel/PDF.

## ✨ Caractéristiques Principales

### 📊 Tableau de Bord
- Statistiques en temps réel
- Nombre total d'archives
- Archives expirant prochainement (30 jours)
- Archives expirées
- Statistiques par département

### 📋 Gestion des Archives
- ✅ Ajouter des archives
- ✏️ Modifier les archives existantes
- ❌ Supprimer les archives
- 🔍 Rechercher et filtrer

### 📁 Informations Complètes par Archive
- ID automatique
- Date d'archivage
- Date de péremption
- Description détaillée
- Département et service
- Emplacement physique (rayon, armoire, boite, etc.)
- Responsable assigné
- Type de document (contrat, facture, dossier technique, etc.)
- Statut (actif, archivé, expiré)
- Commentaires personnalisés

### 💾 Base de Données
- SQLite local et fiable
- Création automatique à la première utilisation
- Gestion complète des relations

### 📤 Export des Données
- 📊 Export en Excel (.xlsx) avec formatage professionnel
- 📄 Export en PDF avec mise en page

### 🎨 Interface Moderne
- Interface utilisateur intuitive et professionnelle
- Menu latéral de navigation
- Tableau d'affichage des archives
- Formulaires clairs et organisés
- Thème moderne avec CustomTkinter

## 🚀 Démarrage Rapide

### Installation des Dépendances
```bash
pip install -r requirements.txt
```

### Lancement de l'Application
```bash
python archive_manager.py
```

## 📋 Structure du Code

L'application suit une architecture bien organisée:

```python
# Structure de la couche métier
database.py          # Gestion de la base de données
├─ Database          # Classe principale pour les opérations DB
├─ add_archive()     # Ajouter une archive
├─ get_all_archives()# Récupérer toutes les archives
├─ search_archives() # Rechercher une archive
├─ filter_archives() # Filtrer les archives
├─ update_archive()  # Modifier une archive
├─ delete_archive()  # Supprimer une archive
└─ get_statistics()  # Obtenir les statistiques

export_utils.py      # Utilitaires d'export
├─ ExportManager     # Gestionnaire d'export
├─ export_to_excel() # Export en Excel
└─ export_to_pdf()   # Export en PDF

archive_manager.py   # Interface graphique
├─ ArchiveManagerApp # Application principale
├─ ArchiveForm       # Formulaire d'ajout/modification
├─ ArchiveTable      # Tableau d'affichage
└─ DashboardFrame    # Tableau de bord
```

## 🔧 Fonctionnalités Avancées

### Notifications Automatiques
- Alertes visuelles pour les archives expirant dans 30 jours
- Signalisation des archives expirées

### Recherche Intelligente
- Recherche sur plusieurs champs (description, département, service, responsable)
- Résultats instantanés

### Filtrage Avancé
- Filtrer par département
- Filtrer par service
- Filtrer par type de document
- Filtrer par statut
- Filtrer par plage de dates

### Statistiques Détaillées
- Vue d'ensemble en temps réel
- Répartition par département
- Alertes d'expiration

## 📊 Exemples de Données

### Départements Prédéfinis
- RH (Ressources Humaines)
- Finance
- Technique
- Autre (personnalisable)

### Types de Documents
- Contrat
- Facture
- Dossier Technique
- RH
- Autre

### Statuts
- Actif (archive en cours)
- Archivé (archive complète)
- Expiré (archive dépassée)

## 💡 Cas d'Usage

1. **Gestion d'Archivage**: Suivre les documents archivés
2. **Conformité**: Respecter les délais de conservation légaux
3. **Organisation**: Localiser les archives rapidement
4. **Reporting**: Générer des rapports d'archives
5. **Audit**: Tracer l'historique complet des archives

## 🛠️ Configuration

### Modifier les Départements
Éditez la liste dans `archive_manager.py` à la ligne du ComboBox `departement`:
```python
values=["RH", "Finance", "Technique", "Autre"]
```

### Modifier les Types de Documents
Éditez la liste dans `archive_manager.py` à la ligne du ComboBox `type_doc`:
```python
values=["Contrat", "Facture", "Dossier Technique", "RH", "Autre"]
```

## 📝 Logs et Débogage

Tous les fichiers incluent des commentaires détaillés pour faciliter la maintenance.

## ✅ Validations

L'application effectue les validations suivantes:
- ✓ Dates obligatoires (format YYYY-MM-DD)
- ✓ Description obligatoire
- ✓ Département obligatoire
- ✓ Vérification des doublons
- ✓ Format des dates

## 🔒 Sécurité

- Queries paramétrées (protection contre l'injection SQL)
- Validation des entrées utilisateur
- Confirmations avant suppression
- Historique des modifications (date_modification)

## 📱 Compatibilité

- Windows ✅
- Linux ✅
- macOS ✅
- Python 3.8+ ✅

## 🐛 Résolution des Problèmes

**Erreur: Module not found**
```bash
pip install -r requirements.txt
```

**Base de données corrompue**
```bash
rm archives.db
python archive_manager.py
```

**Interface lente**
- Limiter le nombre d'archives affichées
- Utiliser la recherche pour filtrer les résultats

## 📌 Améliorations Futures Possibles

- [ ] Authentification utilisateur
- [ ] Synchronisation cloud
- [ ] Import de données
- [ ] Alertes email automatiques
- [ ] Sauvegarde automatique
- [ ] Historique complet des modifications
- [ ] Permissions par rôle
- [ ] Archivage physique QR-code

## 📞 Support et Maintenance

Pour toute modification ou amélioration:
1. Consultez la documentation du code (commentaires détaillés)
2. Modifiez les sections appropriées
3. Testez les changements
4. Sauvegardez la base de données régulièrement

## 📄 Licence

Projet open-source - Libre d'utilisation et de modification

---

**Dernière mise à jour:** 2024
**Version:** 1.0
**Auteur:** Application Archive Manager
