# 🥛 **Controleite**

Sistema para gerenciamento da *Campanha do Leite* desenvolvido para a **Escola SENAI Araraquara**, utilizando **Python**, **Tkinter + TTKBootstrap**, **MySQL** e arquitetura **MVC**.

---

## 📌 **Sobre o Projeto**
O **Controleite** é um sistema que permite:
- Cadastrar turmas;
- Registrar arrecadações (quantidade de leite arrecadada por turma);
- Visualizar inventário completo (totais por turma e total geral);
- Gerar prints (screenshots) das telas para relatórios.

O projeto utiliza um banco MySQL **externo** e se apoia na estrutura organizada do padrão **MVC**.

---

## 🚀 **Tecnologias Utilizadas**
- **Python 3.x**
- **MySQL (externo)**
- **mysql-connector-python**
- **Tkinter**
- **TTKBootstrap** (estilo moderno)
- **Arquitetura MVC**

---

## 📦 **Instalação**
### 🔧 1. Instale o Python e o PIP
Certifique-se de que o Python está instalado.
```bash
python --version
```

### 🔧 2. Instale as dependências com PIP
```bash
pip install mysql-connector-python ttkbootstrap pillow
```

### 🔧 3. Configure seu MySQL externo
Crie um banco chamado **campanha_leite** ou deixe o sistema criar automaticamente.

Edite no código:
```python
DB_CONFIG = {
    'host': 'seu_host',
    'user': 'seu_usuario',
    'password': 'sua_senha',
    'database': 'campanha_leite'
}
```

### 🔧 4. Execute o sistema
```bash
python controleite_app.py
```

---

## 📚 **Arquitetura MVC**
```
/Controleite
 ├── model/      → Banco, tabelas e regras de dados
 ├── view/       → Interface gráfica (Tkinter + TTKBootstrap)
 ├── controller/ → Lógica que conecta modelo e view
 └── main.py     → Inicialização geral
```

---

## ✨ **Funcionalidades Detalhadas**
### ✅ **Cadastro de Turmas**
- Nome da turma
- Professor responsável
- Quantidade de alunos
- Exibição automática na tabela

### ✅ **Registro de Arrecadação**
- Seleção de turma
- Quantidade arrecadada
- Data da arrecadação

### ✅ **Inventário Completo**
- Soma total de leite por turma
- Total geral arrecadado
- Atualização em tempo real

### 📸 **Geração de Prints**
O sistema salva prints automáticos da janela.

Exemplo de arquivo gerado:
```
prints/
 ├── print_turmas_20250101_153000.png
 ├── print_arrecadacao_20250101_153100.png
 └── print_inventario_20250101_153200.png
```

*(adicione aqui seus prints reais quando tiver)*

---

## 🏫 **Público-Alvo**
Este projeto foi desenvolvido especialmente para:

### 🎓 **Escola SENAI Araraquara**
Auxiliando no controle da Campanha do Leite e gerando relatórios organizados.

---

## 🧑‍💻 **Autor(a)**
Desenvolvido por **Julia Fiscarelli Cereda**, com apoio do curso técnico.

---

## 📄 **Licença**
Projeto de código aberto. Uso educacional liberado.

---

