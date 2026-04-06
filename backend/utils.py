from fpdf import FPDF
import pandas as pd
from io import BytesIO

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(80)
        self.cell(30, 10, 'AI Fake Review Detection System', 0, 0, 'C')
        self.ln(20)

    def footer(self):
        self.set_position(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'Page ' + str(self.page_no()) + '/{nb}', 0, 0, 'C')

def generate_pdf_report(stats, history):
    pdf = PDFReport()
    pdf.alias_nb_pages()
    pdf.add_page()
    pdf.set_font('Times', '', 12)
    
    # Summary Section
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Analysis Summary', 0, 1)
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 10, f"Total Reviews Analyzed: {stats['total_reviews']}", 0, 1)
    pdf.cell(0, 10, f"Average Authenticity Score: {stats['avg_authenticity']}%", 0, 1)
    pdf.cell(0, 10, f"Total Fake Reviews Detected: {stats['fake_reviews']}", 0, 1)
    
    sentiment = stats['sentiment_counts']
    pdf.cell(0, 10, f"Sentiment Distribution: Pos: {sentiment['positive']}, Neg: {sentiment['negative']}, Neu: {sentiment['neutral']}", 0, 1)
    pdf.ln(10)
    
    # Detail Section
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Detailed Review History', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    # Table Header
    pdf.set_fill_color(200, 220, 255)
    pdf.cell(100, 10, 'Review Content (Snippet)', 1, 0, 'C', 1)
    pdf.cell(30, 10, 'Classification', 1, 0, 'C', 1)
    pdf.cell(30, 10, 'Score', 1, 0, 'C', 1)
    pdf.cell(30, 10, 'Sentiment', 1, 1, 'C', 1)
    
    for item in history:
        # Sanitize content for Latin-1 (standard FPDF limitation)
        content = item['content'][:100].replace('\n', ' ')
        content = "".join([c if ord(c) < 256 else '?' for c in content])
        
        pdf.cell(100, 10, content, 1)
        pdf.cell(30, 10, item['classification'].capitalize(), 1)
        pdf.cell(30, 10, f"{item['authenticity_score']}%", 1)
        pdf.cell(30, 10, item['sentiment'].capitalize(), 1)
        pdf.ln(10) # Added positive ln to move to next row
        
    return pdf.output(dest='S') # Returns bytes string in fpdf
