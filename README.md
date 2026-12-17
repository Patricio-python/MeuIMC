# 📊 MeuIMC — Monitor de Evolução do IMC

Aplicativo desktop desenvolvido em **Python** com **PyQt5** para acompanhamento diário da evolução do Índice de Massa Corporal (IMC). O projeto foi estruturado com separação clara entre **Frontend** (interface gráfica criada no Qt Designer) e **Backend** (regras de negócio, cálculos e persistência de dados em SQLite).

---

## ✨ Funcionalidades

- **Registro Diário Automático:** Armazena a altura do usuário e registra o peso informado automaticamente com a data do dia (caso haja um novo envio na mesma data, o registro diário é atualizado).
- **Cálculo e Classificação:** Calcula o IMC instantaneamente e informa a classificação correspondente (*Abaixo do peso, Peso normal, Sobrepeso, Obesidade Graus I, II e III*) acompanhada de recomendações gerais de saúde.
- **Gráficos de Evolução:** Exibe a progressão visual do IMC nos **últimos 7 dias** ou **últimos 30 dias** por meio de gráficos interativos com Matplotlib integrados à tela.
- **Persistência Local:** Armazenamento leve e offline utilizando banco de dados **SQLite**.
- **Interface Pensada no Usuário:** Layout responsivo em cartões com paleta de cores suave baseada na psicologia das cores para transmitir tranquilidade e foco.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **PyQt5** & **Qt Designer** (Interface Gráfica)
- **Matplotlib** (Renderização de gráficos)
- **SQLite3** (Banco de dados local)

---

## 📁 Estrutura do Repositório

```text
-MeuIMC/
├── backend.py        # Lógica de cálculo, classificação e persistência no SQLite
├── main.py           # Inicialização da interface, eventos e plotagem dos gráficos
├── requirements.txt  # Dependências do projeto
├── tela_imc.ui       # Arquivo de layout desenvolvido no Qt Designer
└── historico_imc.db  # Banco de dados criado automaticamente na primeira execução
```

---

## 🚀 Como Executar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Patricio-python/-MeuIMC.git
   cd -MeuIMC
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute a aplicação:**
   ```bash
   python main.py
   ```

---

## ⚠️ Aviso

Este aplicativo tem finalidade educacional e de acompanhamento pessoal, não substituindo avaliações, diagnósticos ou orientações de médicos e nutricionistas.
