import sys
from datetime import datetime
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QVBoxLayout, QMessageBox
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from backend import IMCBackend

class AppIMC(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("tela_imc.ui", self)
        self.backend = IMCBackend()
        self.dias_selecionados = 7

        # Configurar área do gráfico
        self.figura = Figure(figsize=(5, 3), dpi=100)
        self.canvas = FigureCanvas(self.figura)
        layout_grafico = QVBoxLayout(self.frame_grafico)
        layout_grafico.addWidget(self.canvas)

        # Carregar altura salva anteriormente, se existir
        altura_salva = self.backend.obter_altura()
        if altura_salva:
            self.input_altura.setText(str(altura_salva))

        # Conectar eventos dos botões
        self.btn_registrar.clicked.connect(self.acao_registrar)
        self.btn_7dias.clicked.connect(lambda: self.atualizar_grafico(7))
        self.btn_30dias.clicked.connect(lambda: self.atualizar_grafico(30))

        # Desenhar gráfico inicial
        self.atualizar_grafico(self.dias_selecionados)

    def acao_registrar(self):
        try:
            altura = float(self.input_altura.text().replace(",", "."))
            peso = float(self.input_peso.text().replace(",", "."))

            if altura <= 0 or peso <= 0 or altura > 3.0:
                raise ValueError("Valores fora do padrão humano.")

            imc, classificacao, recomendacao = self.backend.registrar_peso_hoje(peso, altura)

            self.lbl_imc_atual.setText(f"IMC Atual: {imc:.2f}")
            self.lbl_classificacao.setText(f"Classificação: {classificacao}")
            self.txt_recomendacoes.setText(recomendacao)

            self.atualizar_grafico(self.dias_selecionados)
            QMessageBox.information(self, "Sucesso", "Peso registrado com a data de hoje!")

        except ValueError:
            QMessageBox.warning(self, "Erro de Entrada", "Por favor, insira valores numéricos válidos para altura (ex: 1.75) e peso (ex: 70.5).")

    def atualizar_grafico(self, dias: int):
        self.dias_selecionados = dias
        dados = self.backend.obter_historico(dias)

        self.figura.clear()
        ax = self.figura.add_subplot(111)

        if dados:
            # Formatar data de YYYY-MM-DD para DD/MM
            datas = [datetime.strptime(row[0], "%Y-%m-%d").strftime("%d/%m") for row in dados]
            imcs = [row[1] for row in dados]

            ax.plot(datas, imcs, marker="o", linestyle="-", color="#2b7bba", linewidth=2)
            ax.set_title(f"Evolução do IMC (Últimos {dias} dias)")
            ax.set_ylabel("IMC")
            ax.grid(True, linestyle="--", alpha=0.6)
            self.figura.autofmt_xdate(rotation=45)
        else:
            ax.text(0.5, 0.5, "Sem registros neste período", ha="center", va="center")

        self.canvas.draw()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    janela = AppIMC()
    janela.show()
    sys.exit(app.exec_())
