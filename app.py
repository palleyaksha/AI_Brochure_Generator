
import os
import json
import gradio as gr
from dotenv import load_dotenv
from urllib.parse import urlparse
from functools import lru_cache
from textwrap import wrap

from groq import Groq
from scraper import fetch_website_contents
from scraper import crawl_website

from rag_utils import chunk_text, create_vector_store, retrieve_chunks

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in environment variables")

MODEL = "llama-3.1-8b-instant"

client = Groq(api_key=GROQ_API_KEY)


brochure_system_prompt = """
You are an assistant that analyzes company websites
and creates a short company brochure.

Use the website content to summarize:

- what the company does
- their products
- their mission
- why they are important

Return the brochure in clean Markdown.
Do not include code blocks.
"""


def valid_url(url):

    parsed = urlparse(url)

    return parsed.scheme in ["http", "https"]


@lru_cache(maxsize=10)
def cached_crawl(url):

    return crawl_website(url)


def get_brochure_user_prompt(company_name, url):

    user_prompt = f"""
You are looking at a company called: {company_name}

Here are some relevant pieces of information from the company website.

Use this information to build a short brochure of the company in Markdown.
"""

    website_content = cached_crawl(url)

    if not website_content or len(website_content.strip()) == 0:
        website_content = fetch_website_contents(url)

    website_content = website_content.strip()

    chunks = chunk_text(website_content)

    if len(chunks) == 0:
        return f"Could not extract useful content from {url}"

    index, stored_chunks = create_vector_store(chunks)

    relevant_text = retrieve_chunks(
        f"Describe the company {company_name}, its products, services and mission",
        index,
        stored_chunks
    )

    user_prompt += relevant_text

    return user_prompt[:10000]


def generate_brochure(company_name, url):

    user_prompt = get_brochure_user_prompt(company_name, url)

    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": brochure_system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.7,
        stream=True
    )

    response = ""

    for chunk in stream:

        if chunk.choices[0].delta.content:

            response += chunk.choices[0].delta.content

            yield response


def save_pdf(text, company_name):

    if not text:
        return None

    file_name = f"{company_name.lower()}_brochure.pdf"

    c = canvas.Canvas(file_name, pagesize=letter)

    width, height = letter

    y = height - 50

    lines = []

    for paragraph in text.split("\n"):

        wrapped = wrap(paragraph, 90)

        lines.extend(wrapped)

        lines.append("")

    for line in lines:

        if y < 50:
            c.showPage()
            y = height - 50

        c.drawString(50, y, line)

        y -= 18

    c.save()

    return file_name


def run_app(company_name, url):

    if not company_name or not url:
        yield "Please enter both company name and website URL.", gr.update(interactive=False)
        return

    if not valid_url(url):
        yield "Please enter a valid website URL.", gr.update(interactive=False)
        return

    response = ""

    try:

        for chunk in generate_brochure(company_name, url):

            response = chunk

            yield response, gr.update(interactive=False)

        yield response, gr.update(interactive=True)

    except Exception as e:

        yield f"Error generating brochure: {str(e)}", gr.update(interactive=False)


with gr.Blocks(title="AI Company Brochure Generator") as demo:

    gr.Markdown("# 🚀 AI Company Brochure Generator")

    gr.Markdown(
        "Enter a company name and website URL. The AI will analyze the website and generate a short company brochure."
    )

    with gr.Row():

        company_input = gr.Textbox(
            label="Company Name",
            placeholder="e.g. HuggingFace"
        )

        url_input = gr.Textbox(
            label="Website URL",
            placeholder="https://huggingface.co"
        )

    output = gr.Markdown(label="Generated Brochure")

    with gr.Row():

        generate_btn = gr.Button(
            "Generate Brochure",
            variant="primary"
        )

        download_btn = gr.Button(
            "Download PDF",
            variant="primary",
            interactive=False
        )

    pdf_output = gr.File(label="Download your brochure")

    generate_btn.click(
        fn=run_app,
        inputs=[company_input, url_input],
        outputs=[output, download_btn]
    )

    download_btn.click(
        fn=save_pdf,
        inputs=[output, company_input],
        outputs=pdf_output
    )


demo.queue().launch()
