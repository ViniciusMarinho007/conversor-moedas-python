# Conversor de Moedas em Python

Aplicação desktop desenvolvida em Python utilizando Tkinter, que realiza conversão de moedas em tempo real por meio de uma API pública.

O projeto foi desenvolvido com foco em organização de código, experiência do usuário (UX) e boas práticas, incluindo Light Mode / Dark Mode e separação lógica de responsabilidades.

---

## Funcionalidades

- Conversão entre moedas internacionais
- Consumo de API externa (Frankfurter)
- Interface gráfica com Tkinter
- Light Mode e Dark Mode
- Tratamento de erros (valores inválidos e falha na API)
- Código comentado e organizado para fácil entendimento

---

## Arquitetura do Código

O projeto segue uma arquitetura simples e organizada, separando responsabilidades dentro do mesmo arquivo, sendo um modelo didático e adequado para iniciantes.

### 1. Importações
Responsável por importar bibliotecas externas e nativas:
- tkinter: interface gráfica
- requests: consumo da API
- messagebox: exibição de alertas e mensagens de erro

---

### 2. Temas (Light / Dark)
Os temas da aplicação são definidos como dicionários, facilitando a manutenção e futuras expansões do projeto.  
Cada tema controla:
- Cor de fundo
- Cor do texto
- Cor dos botões
- Cor dos campos de entrada

A troca de tema ocorre dinamicamente, sem a necessidade de reiniciar o aplicativo.

---

### 3. Lógica de Negócio (API)
A lógica de negócio é isolada em uma função responsável exclusivamente por:
- Consultar a API Frankfurter
- Calcular a conversão
- Retornar o valor convertido

Nenhuma regra de interface gráfica é misturada com a lógica de negócio.

---

### 4. Gerenciamento de Tema
Conjunto de funções responsáveis por:
- Aplicar o tema atual na interface
- Alternar entre Light Mode e Dark Mode

Essa abordagem mantém o código mais limpo, reutilizável e fácil de manter.

---

### 5. Ações do Usuário
Funções responsáveis pelas interações do usuário, incluindo:
- Validação dos dados inseridos
- Chamada da API de conversão
- Atualização do resultado exibido
- Exibição de mensagens de erro quando necessário

---

### 6. Interface Gráfica (UI)
Responsável exclusivamente pela construção visual da aplicação:
- Janela principal
- Labels informativos
- Combobox para seleção de moedas
- Campo de entrada para valores
- Botões de ação
- Exibição do resultado da conversão

---

## Interface

### Light Mode
![Light Mode](assets/tela-light.png)

### Dark Mode
![Dark Mode](assets/tela-dark.png)

---

## Tecnologias Utilizadas

- Python 3
- Tkinter
- Requests
- API Frankfurter

---

## Como Executar o Projeto

### Clone o repositório
git clone https://github.com/ViniciusMarinho007/conversor-moedas-python/tree/main
### Entre na pasta do projeto
cd conversor-moedas-python

### Instale as dependências
pip install -r requirements.txt

### Execute o aplicativo
python main.py
