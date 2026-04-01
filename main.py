# Simple SaaS Arch Analyzer
# -> User input interview for feature : output : User Story & Feature List
# -> Generaete DB Schema (SQL) : output : Structured DB Schema
# -> Generate API Architecture : output : documented API endpoints
# -> Security & CVE Scout : output : List of potential vulnerabilities and mitigation strategies
# -> Doc Generator : output : Comprehensive documentation for the generated architecture

from weasyprint import HTML
from markdown import markdown

from methods import generate_user_stories, search_web, generate_db_schema, generate_report
def main():
    user_story= "i want to build a SaaS product that provides AI-powered analytics for e-commerce businesses, helping them optimize their sales and marketing strategies."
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
        result = markdown(text=research_result, output_format="html")
        HTML(string=result).write_pdf("report-1.pdf")
        print("Report berhasil disimpan sebagai report.pdf")
        
    except Exception as e:
        print(f"Gagal menyimpan file: {e}")

if __name__ == "__main__":
    main()