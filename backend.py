import sqlite3
from datetime import datetime, timedelta

class IMCBackend:
    def __init__(self, db_name="historico_imc.db"):
        self.db_name = db_name
        self._criar_tabela()

    def _conectar(self):
        return sqlite3.connect(self.db_name)

    def _criar_tabela(self):
        with self._conectar() as conn:
            cursor = conn.cursor()
            # Tabela de configurações (para guardar a altura fixa do usuário)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuario (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    altura REAL
                )
            """)
            # Tabela de registros diários
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS registros (
                    data TEXT PRIMARY KEY,
                    peso REAL,
                    imc REAL
                )
            """)
            conn.commit()

    def salvar_altura(self, altura: float):
        with self._conectar() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT OR REPLACE INTO usuario (id, altura) VALUES (1, ?)", (altura,))
            conn.commit()

    def obter_altura(self):
        with self._conectar() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT altura FROM usuario WHERE id = 1")
            resultado = cursor.fetchone()
            return resultado[0] if resultado else None

    def calcular_imc(self, peso: float, altura: float) -> float:
        return round(peso / (altura ** 2), 2)

    def classificar_imc(self, imc: float) -> tuple[str, str]:
        if imc < 18.5:
            return (
                "Abaixo do peso",
                "Recomendação: Procure um nutricionista para avaliar a ingestão calórica e ganhar massa de forma saudável."
            )
        elif 18.5 <= imc < 25.0:
            return (
                "Peso normal (Eutrofia)",
                "Recomendação: Excelente! Mantenha uma alimentação equilibrada e pratique atividades físicas regularmente."
            )
        elif 25.0 <= imc < 30.0:
            return (
                "Sobrepeso",
                "Recomendação: Atenção à alimentação. Reduza ultraprocessados e inclua exercícios aeróbicos na rotina."
            )
        elif 30.0 <= imc < 35.0:
            return (
                "Obesidade Grau I",
                "Recomendação: Busque acompanhamento médico e nutricional para iniciar um plano seguro de reeducação alimentar."
            )
        elif 35.0 <= imc < 40.0:
            return (
                "Obesidade Grau II",
                "Recomendação: Risco moderado/alto para a saúde. Recomenda-se acompanhamento multidisciplinar com médicos."
            )
        else:
            return (
                "Obesidade Grau III",
                "Recomendação: Risco elevado. Procure orientação médica especializada com prioridade."
            )

    def registrar_peso_hoje(self, peso: float, altura: float):
        self.salvar_altura(altura)
        imc = self.calcular_imc(peso, altura)
        data_hoje = datetime.now().strftime("%Y-%m-%d")

        with self._conectar() as conn:
            cursor = conn.cursor()
            # Se registrar duas vezes no mesmo dia, atualiza o peso do dia
            cursor.execute("""
                INSERT OR REPLACE INTO registros (data, peso, imc)
                VALUES (?, ?, ?)
            """, (data_hoje, peso, imc))
            conn.commit()

        classificacao, recomendacao = self.classificar_imc(imc)
        return imc, classificacao, recomendacao

    def obter_historico(self, dias: int):
        data_limite = (datetime.now() - timedelta(days=dias)).strftime("%Y-%m-%d")
        with self._conectar() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT data, imc FROM registros
                WHERE data >= ?
                ORDER BY data ASC
            """, (data_limite,))
            return cursor.fetchall()
