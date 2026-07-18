🚀 Automação de Cadastro de Produtos (RPA) | Product Registration Automation

*[English version below](#english-version)*

Este projeto é um script de automação (Robotic Process Automation) desenvolvido em Python para otimizar e acelerar o cadastro de produtos em um sistema web. O robô lê uma base de dados externa e insere as informações campo a campo na interface, reduzindo o trabalho manual a zero.

## 🛠️ Tecnologias Utilizadas

*   **Python:** Linguagem principal do projeto.
*   **PyAutoGUI:** Automação dos comandos de teclado e mouse.
*   **Pandas:** Leitura e manipulação da base de dados (CSV).
*   **Pyperclip:** Tratamento de caracteres especiais para evitar erros de digitação de URL.
*   **Python-dotenv:** Proteção de credenciais e senhas sensíveis usando variáveis de ambiente.

## ⚙️ Como funciona

https://github.com/user-attachments/assets/17b178e3-564a-4a4f-a19e-520a09462727



1. O script inicializa o navegador de forma automatizada.
2. Acessa o link do sistema e realiza o login puxando as credenciais seguras de um arquivo `.env` local.
3. Importa a base de dados do arquivo `produtos.csv`.
4. Um loop é iniciado, percorrendo cada linha da tabela e preenchendo os campos do formulário web correspondentes (código, marca, tipo, categoria, preço, custo e observações).
5. O processo se repete até que todos os itens do arquivo CSV estejam cadastrados.

## 🔒 Segurança

As senhas e usuários do sistema não estão expostos no código. Foi implementado o uso de variáveis de ambiente (`.env`), garantindo que os dados sensíveis permaneçam apenas no ambiente local de execução, sendo ignorados pelo controle de versão do Git.

---

<a id="english-version"></a>
# 🚀 Product Registration Automation (RPA)

This project is an automation script (Robotic Process Automation) developed in Python to optimize and speed up product registration in a web system. The bot reads an external database and inserts the information field by field into the interface, reducing manual work to zero.

## 🛠️ Technologies Used

*   **Python:** Main language of the project.
*   **PyAutoGUI:** Automation of keyboard and mouse commands.
*   **Pandas:** Reading and manipulation of the database (CSV).
*   **Pyperclip:** Handling special characters to avoid URL typing errors.
*   **Python-dotenv:** Protection of credentials and sensitive passwords using environment variables.

## ⚙️ How it works

1. The script initializes the browser automatically.
2. Accesses the system link and logs in by fetching secure credentials from a local `.env` file.
3. Imports the database from the `produtos.csv` file.
4. A loop is started, iterating through each row of the table and filling in the corresponding web form fields (code, brand, type, category, price, cost, and observations).
5. The process repeats until all items from the CSV file are registered.

## 🔒 Security

System passwords and users are not exposed in the code. The use of environment variables (`.env`) was implemented, ensuring that sensitive data remains only in the local execution environment, being ignored by Git version control.
