from xhtml2pdf import pisa

def convert_html_to_pdf(html_string, pdf_path):
    with open(pdf_path, "wb") as pdf_file:
        pisa_status = pisa.CreatePDF(html_string, dest=pdf_file)
        
    return not pisa_status.err

# HTML content
html_content = '''
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <title>Multi‑Page Report with Charts</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      margin: 40px;
      line-height: 1.4;
      color: #333;
    }
    h1 { color: #1F618D; text-align: center; margin-top: 0; }
    h2 { color: #2874A6; margin-top: 40px; border-bottom: 2px solid #2874A6; padding-bottom: 5px; }
    p { font-size: 13px; margin-bottom: 15px; }
    .colored-box {
      background-color: #D6EAF8;
      padding: 10px;
      margin: 15px 0;
      border-left: 5px solid #2E86C1;
    }
    .gradient-box {
      background: linear-gradient(90deg, #FAD7A0, #F5B041);
      color: #1B2631;
      padding: 15px;
      border-radius: 8px;
      margin-bottom: 20px;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 10px;
      margin-bottom: 30px;
    }
    th, td {
      border: 1px solid #999;
      padding: 8px;
      text-align: left;
    }
    th { background-color: #A9CCE3; }
    .image-center {
      text-align: center;
      margin: 20px 0;
    }
    .footer {
      text-align: center;
      font-size: 11px;
      color: #777;
      margin-top: 30px;
    }
    /* Page break for xhtml2pdf */
    .page-break { page-break-after: always; }
  </style>
</head>
<body>

  <!-- Cover / Title Page -->
  <div class="cover">
    <h1>Quarterly Business Report</h1>
    <p><strong>Date:</strong> 2025‑11‑25</p>
    <p><strong>Prepared by:</strong> Your Company Name</p>
    <div class="image-center">
      <img src="https://images.unsplash.com/photo-1556767576-c163f1a3482f?ixlib=rb-1.2.1&auto=format&fit=crop&w=600&q=80" alt="Business" width="400" />
    </div>
  </div>

  <div class="page-break"></div>

  <!-- Introduction -->
  <h2>Introduction</h2>
  <p>
    This quarterly report provides a comprehensive overview of the company’s performance across major domains including sales, operations, marketing, and growth strategy.
  </p>
  <p>
    In this report, you will find key highlights, data-driven charts, and visual summaries to help stakeholders make informed decisions.
  </p>

  <!-- Highlights -->
  <h2>Key Highlights</h2>
  <div class="colored-box">
    <p>• Revenue increased by 15% compared to last quarter.</p>
    <p>• Customer acquisition grew by 8%, driven by digital campaigns.</p>
    <p>• Operational costs reduced by 5% through process optimization.</p>
  </div>

  <div class="gradient-box">
    <h3>Strategic Initiatives</h3>
    <p>We launched a new product line which is expected to contribute significantly to next quarter’s revenue. Also, we are expanding to two new markets.</p>
  </div>

  <div class="page-break"></div>

  <!-- Team Section with Real Images -->
  <h2>Meet the Team</h2>
  <div class="image-center">
    <img src="https://images.unsplash.com/photo-1522075469751-3a6694fb2f61?ixlib=rb-1.2.1&auto=format&fit=crop&w=500&q=80" alt="Team Meeting" width="300" style="margin: 10px;" />
    <img src="https://images.unsplash.com/photo-1531251445707-1f000e1e87d0?ixlib=rb-1.2.1&auto=format&fit=crop&w=500&q=80" alt="Team Discussion" width="300" style="margin: 10px;" />
  </div>

  <p>
    Our team consists of highly motivated individuals across engineering, marketing, operations, and customer support. We believe in cross-functional collaboration and data-driven decision making.
  </p>

  <div class="page-break"></div>

  <!-- Charts Section (Using xhtml2pdf Canvas) -->
  <h2>Performance Charts</h2>

  <p>Here is a bar chart that summarizes quarterly revenue growth across business units:</p>
  <canvas type="graph" width="400" height="200">
  {
    "data": [
      [120, 150, 180, 210],   /* Q1, Q2, Q3, Q4 revenues */
      [80, 100, 140, 160]     /* Another business unit */
    ],
    "labels": ["Q1", "Q2", "Q3", "Q4"],
    "type": "verticalbar",
    "title": { "_text": "Revenue by Quarter", "x": 200, "y": 180 },
    "legend": ["Product A", "Product B"],
    "bars": { "strokeColor": ["#1F618D", "#2874A6"] },
    "categoryAxis": { "strokeColor": "#555" }
  }
  </canvas>

  <p>And here is a pie chart showing customer distribution by region:</p>
  <canvas type="graph" width="300" height="200">
  {
    "data": [[40, 25, 20, 15]],
    "labels": ["North America", "Europe", "Asia", "Other"],
    "type": "pie",
    "title": { "_text": "Customer Base by Region", "x": 150, "y": 180 },
    "legend": ["North America", "Europe", "Asia", "Other"]
  }
  </canvas>

  <div class="page-break"></div>

  <!-- Detailed Table Section -->
  <h2>Financial Summary</h2>
  <table>
    <tr><th>Metric</th><th>Value</th><th>Change YoY</th></tr>
    <tr><td>Revenue</td><td>$2,500,000</td><td>+15%</td></tr>
    <tr><td>Net Profit</td><td>$600,000</td><td>+10%</td></tr>
    <tr><td>Operating Cost</td><td>$1,200,000</td><td>-5%</td></tr>
    <tr><td>New Customers</td><td>2,300</td><td>+8%</td></tr>
  </table>

  <h2>Marketing & Sales</h2>
  <p>
    This quarter, our digital marketing efforts focused on social media ads, SEO, and partner campaigns.  
    The result was a 12% increase in web traffic and a 8% boost in conversion rate.
    We also launched two new channel partnerships.
  </p>

  <p>
    Our sales team reported strong traction in enterprise clients. The pipeline has grown by 20%, and several deals are expected to close next quarter.
  </p>

  <div class="page-break"></div>

  <!-- References / Footnotes -->
  <h2>References</h2>
  <ul>
    <li><a href="https://unsplash.com">Images from Unsplash</a></li>
    <li><a href="https://xhtml2pdf.readthedocs.io/en/latest/graphics.html">xhtml2pdf Chart Documentation</a></li>
  </ul>

  <div class="footer">
    Page 4 | Confidential Report — © 2025 Your Company
  </div>

</body>
</html>
'''

# Generate PDF
pdf_path = "chat-level.pdf"
if convert_html_to_pdf(html_content, pdf_path):
    print(f"PDF generated and saved at {pdf_path}")
else:
    print("PDF generation failed")
