"""
Database layer for archive management.
Handles all SQLite database operations.
"""

import sqlite3
from datetime import datetime
from typing import List, Dict, Tuple, Optional
import os


class Database:
    """Manages SQLite database for archive management."""
    
    def __init__(self, db_path: str = "archives.db"):
        """Initialize database connection."""
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self) -> sqlite3.Connection:
        """Get database connection with row factory."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self) -> None:
        """Create tables if they don't exist."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create archives table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS archives (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date_archivage DATE NOT NULL,
                date_peremption DATE NOT NULL,
                description TEXT NOT NULL,
                departement TEXT NOT NULL,
                service TEXT NOT NULL,
                emplacement TEXT NOT NULL,
                responsable TEXT NOT NULL,
                type_document TEXT NOT NULL,
                statut TEXT NOT NULL DEFAULT 'actif',
                commentaires TEXT,
                date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                date_modification TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_archive(self, archive_data: Dict) -> int:
        """Add a new archive to the database."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO archives 
            (date_archivage, date_peremption, description, departement, service,
             emplacement, responsable, type_document, statut, commentaires)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            archive_data.get('date_archivage'),
            archive_data.get('date_peremption'),
            archive_data.get('description'),
            archive_data.get('departement'),
            archive_data.get('service'),
            archive_data.get('emplacement'),
            archive_data.get('responsable'),
            archive_data.get('type_document'),
            archive_data.get('statut', 'actif'),
            archive_data.get('commentaires')
        ))
        
        archive_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return archive_id
    
    def get_all_archives(self) -> List[Dict]:
        """Retrieve all archives from the database."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM archives ORDER BY date_modification DESC')
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def get_archive_by_id(self, archive_id: int) -> Optional[Dict]:
        """Retrieve a specific archive by ID."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM archives WHERE id = ?', (archive_id,))
        row = cursor.fetchone()
        conn.close()
        
        return dict(row) if row else None
    
    def search_archives(self, query: str) -> List[Dict]:
        """Search archives by description or other text fields."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        search_pattern = f'%{query}%'
        cursor.execute('''
            SELECT * FROM archives 
            WHERE description LIKE ? 
               OR departement LIKE ? 
               OR service LIKE ? 
               OR responsable LIKE ?
            ORDER BY date_modification DESC
        ''', (search_pattern, search_pattern, search_pattern, search_pattern))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def filter_archives(self, filters: Dict) -> List[Dict]:
        """Filter archives by specified criteria."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = 'SELECT * FROM archives WHERE 1=1'
        params = []
        
        if filters.get('departement'):
            query += ' AND departement = ?'
            params.append(filters['departement'])
        
        if filters.get('service'):
            query += ' AND service = ?'
            params.append(filters['service'])
        
        if filters.get('emplacement'):
            query += ' AND emplacement = ?'
            params.append(filters['emplacement'])
        
        if filters.get('statut'):
            query += ' AND statut = ?'
            params.append(filters['statut'])
        
        if filters.get('type_document'):
            query += ' AND type_document = ?'
            params.append(filters['type_document'])
        
        if filters.get('date_debut'):
            query += ' AND date_archivage >= ?'
            params.append(filters['date_debut'])
        
        if filters.get('date_fin'):
            query += ' AND date_archivage <= ?'
            params.append(filters['date_fin'])
        
        query += ' ORDER BY date_modification DESC'
        cursor.execute(query, params)
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def update_archive(self, archive_id: int, archive_data: Dict) -> bool:
        """Update an existing archive."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE archives SET
            date_archivage = ?,
            date_peremption = ?,
            description = ?,
            departement = ?,
            service = ?,
            emplacement = ?,
            responsable = ?,
            type_document = ?,
            statut = ?,
            commentaires = ?,
            date_modification = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (
            archive_data.get('date_archivage'),
            archive_data.get('date_peremption'),
            archive_data.get('description'),
            archive_data.get('departement'),
            archive_data.get('service'),
            archive_data.get('emplacement'),
            archive_data.get('responsable'),
            archive_data.get('type_document'),
            archive_data.get('statut'),
            archive_data.get('commentaires'),
            archive_id
        ))
        
        success = cursor.rowcount > 0
        conn.commit()
        conn.close()
        
        return success
    
    def delete_archive(self, archive_id: int) -> bool:
        """Delete an archive from the database."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM archives WHERE id = ?', (archive_id,))
        success = cursor.rowcount > 0
        conn.commit()
        conn.close()
        
        return success
    
    def get_statistics(self) -> Dict:
        """Get dashboard statistics."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Total archives
        cursor.execute('SELECT COUNT(*) as total FROM archives')
        total = cursor.fetchone()['total']
        
        # Expired archives
        cursor.execute('SELECT COUNT(*) as total FROM archives WHERE date_peremption < DATE("now") AND statut != "expiré"')
        expired = cursor.fetchone()['total']
        
        # Expiring soon (30 days)
        cursor.execute('''
            SELECT COUNT(*) as total FROM archives 
            WHERE date_peremption BETWEEN DATE("now") AND DATE("now", "+30 days")
            AND statut = "actif"
        ''')
        expiring_soon = cursor.fetchone()['total']
        
        # Statistics by department
        cursor.execute('''
            SELECT departement, COUNT(*) as count FROM archives 
            GROUP BY departement
            ORDER BY count DESC
        ''')
        dept_stats = {row['departement']: row['count'] for row in cursor.fetchall()}
        
        conn.close()
        
        return {
            'total_archives': total,
            'expired_archives': expired,
            'expiring_soon': expiring_soon,
            'department_stats': dept_stats
        }
    
    def get_expiring_archives(self, days: int = 30) -> List[Dict]:
        """Get archives expiring within specified days."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute(f'''
            SELECT * FROM archives 
            WHERE date_peremption BETWEEN DATE("now") AND DATE("now", "+{days} days")
            AND statut = "actif"
            ORDER BY date_peremption ASC
        ''')
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def get_unique_values(self, column: str) -> List[str]:
        """Get unique values for a specific column."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute(f'SELECT DISTINCT {column} FROM archives ORDER BY {column}')
        values = [row[0] for row in cursor.fetchall()]
        conn.close()
        
        return values
