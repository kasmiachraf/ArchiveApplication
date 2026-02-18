"""
Export utilities for archives.
Handles Excel and PDF exports.
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib import colors
from typing import List, Dict
from datetime import datetime


class ExportManager:
    """Manages data export to Excel and PDF formats."""
    
    @staticmethod
    def export_to_excel(archives: List[Dict], filepath: str) -> bool:
        """Export archives to Excel file."""
        try:
            wb = Workbook()
            ws = wb.active
            ws.title = "Archives"
            
            # Define headers
            headers = [
                "ID", "Date Archivage", "Date Péremption", "Description",
                "Département", "Service", "Emplacement", "Responsable",
                "Type Document", "Statut", "Commentaires"
            ]
            
            # Write headers
            ws.append(headers)
            
            # Style headers
            header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            header_font = Font(bold=True, color="FFFFFF")
            
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center", vertical="center")
            
            # Write data
            for archive in archives:
                row = [
                    archive.get('id', ''),
                    archive.get('date_archivage', ''),
                    archive.get('date_peremption', ''),
                    archive.get('description', ''),
                    archive.get('departement', ''),
                    archive.get('service', ''),
                    archive.get('emplacement', ''),
                    archive.get('responsable', ''),
                    archive.get('type_document', ''),
                    archive.get('statut', ''),
                    archive.get('commentaires', '')
                ]
                ws.append(row)
            
            # Auto-adjust column widths
            for column in ws.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                ws.column_dimensions[column_letter].width = adjusted_width
            
            # Add borders to all cells
            thin_border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            
            for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
                for cell in row:
                    cell.border = thin_border
                    cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            
            wb.save(filepath)
            return True
        
        except Exception as e:
            print(f"Erreur lors de l'export Excel: {e}")
            return False
    
    @staticmethod
    def export_to_pdf(archives: List[Dict], filepath: str, title: str = "Rapport des Archives") -> bool:
        """Export archives to PDF file."""
        try:
            # Create PDF document
            doc = SimpleDocTemplate(filepath, pagesize=A4)
            elements = []
            styles = getSampleStyleSheet()
            
            # Add title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=18,
                textColor=colors.HexColor('#4472C4'),
                spaceAfter=30,
                alignment=1  # Center alignment
            )
            
            title_para = Paragraph(title, title_style)
            elements.append(title_para)
            
            # Add timestamp
            timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            timestamp_style = ParagraphStyle(
                'Timestamp',
                parent=styles['Normal'],
                fontSize=9,
                textColor=colors.grey,
                spaceAfter=20,
                alignment=1
            )
            elements.append(Paragraph(f"Généré le: {timestamp}", timestamp_style))
            elements.append(Spacer(1, 0.3*inch))
            
            # Prepare table data
            table_data = [
                ["ID", "Date Arch.", "Date Pérem.", "Description", "Dept.", "Service", "Statut"]
            ]
            
            for archive in archives:
                row = [
                    str(archive.get('id', '')),
                    str(archive.get('date_archivage', ''))[:10],
                    str(archive.get('date_peremption', ''))[:10],
                    str(archive.get('description', ''))[:20],
                    str(archive.get('departement', ''))[:8],
                    str(archive.get('service', ''))[:8],
                    str(archive.get('statut', ''))[:8]
                ]
                table_data.append(row)
            
            # Create table
            table = Table(table_data, colWidths=[0.6*inch, 1*inch, 1*inch, 1.8*inch, 0.8*inch, 0.8*inch, 0.8*inch])
            
            # Style table
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4472C4')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F2F2F2')]),
                ('FONTSIZE', (0, 1), (-1, -1), 8),
                ('LEFTPADDING', (0, 0), (-1, -1), 6),
                ('RIGHTPADDING', (0, 0), (-1, -1), 6),
            ]))
            
            elements.append(table)
            
            # Build PDF
            doc.build(elements)
            return True
        
        except Exception as e:
            print(f"Erreur lors de l'export PDF: {e}")
            return False
