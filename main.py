from flask import Flask, render_template, request, send_file
import os
from weasyprint import HTML
import base64
import io
import csv
from datetime import datetime

app = Flask(__name__)

def format_date_br(date_str):
    if not date_str:
        return ""
    try:
        # Tenta converter de YYYY-MM-DD para DD/MM/YYYY
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        return dt.strftime('%d/%m/%Y')
    except Exception:
        return date_str

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-pdf', methods=['POST'])
def generate_pdf():
    data = request.form.to_dict()

    # Decodificar as assinaturas base64 para uso no HTML
    signature_comprador_data = data.get('signature_comprador')
    signature_vendedor_data = data.get('signature_vendedor')
    
    # Formatar data de venda e data de geração
    data_venda_formatada = format_date_br(data.get('data_venda'))
    data_geracao = datetime.now().strftime('%d/%m/%Y %H:%M:%S')

    # Construir o HTML para o PDF
    # Usaremos um template simples por enquanto, mas isso pode ser expandido
    # para usar um template Jinja2 mais complexo se necessário.
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Contrato de Compra e Venda</title>
        <style>
            body {{ font-family: sans-serif; margin: 20mm; }}
            .header {{ text-align: center; margin-bottom: 20mm; }}
            .section {{ margin-bottom: 10mm; }}
            .signature-box {{ border: 1px solid #ccc; padding: 10mm; text-align: center; margin-top: 10mm; }}
            .signature-img {{ max-width: 100%; max-height: 100px; }}
            .footer {{ margin-top: 20mm; font-size: 10px; color: #666; text-align: center; border-top: 1px solid #eee; padding-top: 5mm; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Contrato de Compra e Venda</h1>
            <p>MotoCred Veículos</p>
        </div>

        <div class="section">
            <h2>Dados do Cliente</h2>
            <p><strong>Nome:</strong> {data.get('cliente_nome')}</p>
            <p><strong>CPF/CNPJ:</strong> {data.get('cliente_cpf')}</p>
            <p><strong>Telefone:</strong> {data.get('cliente_tel')}</p>
            <p><strong>Endereço:</strong> {data.get('cliente_end')}</p>
        </div>

        <div class="section">
            <h2>Dados do Veículo</h2>
            <p><strong>Marca/Modelo:</strong> {data.get('veic_modelo')}</p>
            <p><strong>Ano:</strong> {data.get('veic_ano')}</p>
            <p><strong>Placa:</strong> {data.get('veic_placa')}</p>
            <p><strong>Valor:</strong> R$ {data.get('valor')}</p>
            <p><strong>Data da Venda:</strong> {data_venda_formatada}</p>
            <p><strong>Observações:</strong> {data.get('obs')}</p>
        </div>

        <div class="section">
            <h2>Dados da Empresa</h2>
            <p><strong>Nome:</strong> {data.get('empres_nome')}</p>
            <p><strong>Endereço:</strong> {data.get('empresa_end')}</p>
            <p><strong>Telefone:</strong> {data.get('empresa_tel')}</p>
        </div>

        <div class="section">
            <h2>Assinaturas</h2>
            <div style="display: flex; justify-content: space-around;">
                <div class="signature-box">
                    <p>Assinatura do Comprador</p>
                    {f'<img src="{signature_comprador_data}" class="signature-img">' if signature_comprador_data else '<p>(Sem assinatura)</p>'}
                </div>
                <div class="signature-box">
                    <p>Assinatura do Vendedor</p>
                    {f'<img src="{signature_vendedor_data}" class="signature-img">' if signature_vendedor_data else '<p>(Sem assinatura)</p>'}
                </div>
            </div>
        </div>

        <div class="footer">
            Documento gerado eletronicamente por MotoCred — em: {data_geracao}
        </div>
    </body>
    </html>
    """

    # Gerar o PDF
    pdf = HTML(string=html_content).write_pdf()

    # Enviar o PDF como resposta
    return send_file(
        io.BytesIO(pdf),
        mimetype='application/pdf',
        as_attachment=True,
        download_name='contrato_motocred.pdf'
    )

@app.route('/save-client-csv', methods=['POST'])
def save_client_csv():
    data = request.form.to_dict()
    csv_data = io.StringIO()
    csv_writer = csv.writer(csv_data)
    csv_writer.writerow(data.keys())
    csv_writer.writerow(data.values())
    csv_data.seek(0)
    return send_file(
        io.BytesIO(csv_data.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name='dados_cliente.csv'
    )

if __name__ == '__main__':
    app.run(debug=True)