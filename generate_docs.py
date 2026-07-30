import os
import asyncio
from playwright.async_api import async_playwright
import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

async def generate_pdf():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        html_path = os.path.abspath('panfleto.html')
        await page.goto(f"file:///{html_path}")
        await page.wait_for_timeout(3000)
        
        pdf_path = r'C:\Users\Arthur Vianna\Desktop\Serralheria\panfleto.pdf'
        await page.pdf(path=pdf_path, format="A4", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        await browser.close()
        print(f"PDF saved to {pdf_path}")

def generate_word():
    doc = docx.Document()
    
    # Title
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("SERRALHERIA SÃO FRANCISCO")
    run.font.size = Pt(28)
    run.bold = True
    
    # Logo
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    logo_path = r"assets\logo.png"
    if os.path.exists(logo_path):
        p.add_run().add_picture(logo_path, width=Inches(1.5))
        
    # Info
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("Nossos Trabalhos & Serviços\n").bold = True
    
    # Add a table for the 7 images
    table = doc.add_table(rows=3, cols=3)
    table.alignment = WD_ALIGN_PARAGRAPH.CENTER
    images = [f"assets\\servico{i}.png" for i in range(1, 8)]
    
    idx = 0
    for row in range(3):
        for col in range(3):
            if idx < len(images):
                cell = table.cell(row, col)
                p_cell = cell.paragraphs[0]
                p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
                if os.path.exists(images[idx]):
                    p_cell.add_run().add_picture(images[idx], width=Inches(1.8))
                idx += 1
                
    # Contact Info
    doc.add_paragraph("\n")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("Endereço: ").bold = True
    p.add_run("No final da Rua Inglaterra | Sta Cruz - Aracruz - ES\n")
    p.add_run("Proprietário: ").bold = True
    p.add_run("Júlio César\n")
    p.add_run("Telefone / WhatsApp: ").bold = True
    p.add_run("(27) 99664-6829 / (27) 99631-6645")
    
    word_path = r"C:\Users\Arthur Vianna\Desktop\Serralheria\panfleto_novo.docx"
    doc.save(word_path)
    print(f"Word doc saved to {word_path}")

async def main():
    print("Generating Word document...")
    try:
        generate_word()
    except Exception as e:
        print(f"Error generating Word doc: {e}")
        
    print("Generating PDF from HTML...")
    try:
        await generate_pdf()
    except Exception as e:
        print(f"Error generating PDF: {e}")

if __name__ == "__main__":
    asyncio.run(main())
