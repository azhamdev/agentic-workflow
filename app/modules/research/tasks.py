from weasyprint import HTML
from markdown import markdown

from methods import generate_user_stories, search_web, generate_db_schema, generate_report


def research():
    user_story= "i want to have a website to sell my products online, with features like product listing, shopping cart, and payment processing."
    research_context = ""
    
    # Asumsi fungsi ini mengembalikan objek/list dari user stories
    userstories = generate_user_stories(user_story)

    for user_story in userstories.user_story:
        try:
            print(f"Processing: {user_story}")
            
            # 1. Search Web
            result = search_web(user_story)
            current_research = f"User Story: {user_story}\nSummary of Search Result: {result}\n\n"
            research_context += current_research
            
            # 2. Generate DB Schema (dengan context yang terus bertambah agar kohesif)
            db_schema = generate_db_schema(user_story, research_context=research_context)
            research_context += f"DB Schema: {db_schema}\n\n"
        
            research_result = generate_report(user_story, research_context=research_context)
            
        except Exception as e:
            print(f"Error processing user story '{user_story}': {e}")
            research_context += f"Error processing this story: {e}\n\n"
            continue # Lanjut ke user story berikutnya jika terjadi error

    try:
        # 1. Tambahkan extensions=['tables', 'fenced_code'] agar markdown mengenali tabel dan blok kode
        html_body = markdown(text=research_result, extensions=['tables', 'fenced_code'], output_format="html")
        
        # 2. Buat CSS dasar untuk merapikan tabel (dan tampilan umum lainnya)
        css_style = """
        <style>
            body {
                font-family: Arial, sans-serif;
                line-height: 1.6;
            }
            table {
                width: 100%;
                border-collapse: collapse;
                margin-bottom: 20px;
            }
            th, td {
                border: 1px solid #dddddd;
                padding: 8px;
                text-align: left;
            }
            th {
                background-color: #f4f4f4;
                font-weight: bold;
            }
            code {
                background-color: #f4f4f4;
                padding: 2px 4px;
                border-radius: 4px;
            }
            pre code {
                display: block;
                padding: 10px;
                overflow-x: auto;
            }
        </style>
        """
        
        # 3. Gabungkan CSS dengan HTML dari Markdown
        full_html = css_style + html_body
        
        # 4. Generate PDF
        HTML(string=full_html).write_pdf("report-2.pdf")
        print("Report berhasil disimpan sebagai report-2.pdf")
        
    except Exception as e:
        print(f"Gagal menyimpan file: {e}")

def research_task():
    research()