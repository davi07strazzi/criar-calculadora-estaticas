from flask import Flask, render_template, request
import mysql.connector
from datetime import datetime

app = Flask(__name__)

# Configuração do MySQL
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",           # altere se seu usuário for diferente
        password="102030",           # coloque sua senha do MySQL aqui
        database="calculadora_python"
    )

@app.route('/', methods=['GET', 'POST'])
def calculadora():
    resultado = None
    erro = None
    conta_str = ""

    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            operador = request.form['operador']

            if operador == '+':
                resultado = num1 + num2
                conta_str = f"{num1} + {num2}"
            elif operador == '-':
                resultado = num1 - num2
                conta_str = f"{num1} - {num2}"
            elif operador == '*':
                resultado = num1 * num2
                conta_str = f"{num1} * {num2}"
            elif operador == '/':
                if num2 == 0:
                    erro = "Não é possível dividir por zero!"
                else:
                    resultado = num1 / num2
                    conta_str = f"{num1} / {num2}"
            else:
                erro = "Operador inválido!"

            # Salvar no banco de dados
            if resultado is not None and not erro:
                conn = get_db_connection()
                cursor = conn.cursor()
                
                sql = "INSERT INTO historico (conta, resultado, operacao) VALUES (%s, %s, %s)"
                cursor.execute(sql, (conta_str, resultado, operador))
                conn.commit()
                cursor.close()
                conn.close()

        except ValueError:
            erro = "Por favor, digite números válidos!"

    return render_template('index.html', resultado=resultado, erro=erro, conta=conta_str)

# Nova rota para Estatísticas
@app.route('/estatisticas')
def estatisticas():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT 
            COUNT(*) as total_operacoes,
            ROUND(AVG(resultado), 4) as media_resultados,
            MAX(resultado) as maior_resultado,
            MIN(resultado) as menor_resultado
        FROM historico
    """)
    
    stats = cursor.fetchone()
    cursor.close()
    conn.close()
    
    return render_template('estatisticas.html', stats=stats)

if __name__ == '__main__':
    app.run(debug=True)