# app/converter.py

import pandas as pd

def convert_excel_to_html(input_path: str, output_path: str):
    df = pd.read_excel(input_path)

    # Pandas'ın çıktısını alalım
    raw_html = df.to_html(index=False, border=0, classes="excel-table")

    # Bootstrap'siz, responsive ve inline stilli yapı
    full_html = f"""
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <title>Excel'den Dönüştürülen Tablo</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 20px;
                background-color: #f9f9f9;
            }}
            .excel-container {{
                overflow-x: auto;
                border: 1px solid #ddd;
                border-radius: 6px;
                background-color: #fff;
                padding: 15px;
                box-shadow: 0 2px 6px rgba(0,0,0,0.1);
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                font-size: 14px;
            }}
            th, td {{
                border: 1px solid #ddd;
                padding: 10px;
                text-align: center;
                white-space: nowrap;
            }}
            th {{
                background-color: #f2f2f2;
                font-weight: bold;
            }}
            @media (max-width: 768px) {{
                table, thead, tbody, th, td, tr {{
                    display: block;
                }}
                th {{
                    position: absolute;
                    top: -9999px;
                    left: -9999px;
                }}
                td {{
                    position: relative;
                    padding-left: 50%;
                    text-align: left;
                }}
                td:before {{
                    position: absolute;
                    top: 10px;
                    left: 10px;
                    white-space: nowrap;
                    font-weight: bold;
                    content: attr(data-label);
                }}
            }}
        </style>
    </head>
    <body>
        <div class="excel-container">
            {raw_html}
        </div>
    </body>
    </html>
    """

    # data-label özelliklerini eklemek için raw_html üzerinde oynama istersen yapabilirim

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_html)
