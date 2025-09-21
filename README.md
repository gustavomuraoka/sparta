# Teste técnico SPARTA | API REST  

Essa API foi desenvolvida por Gustavo Muraoka Silva, participante do processo de seleção da vaga de Back-end Jr da Sparta Fundos de Investimento.

## Requisitos

- Receber um JSON com dados acerca da taxa de administração e das cotas de determinado fundo de investimento;
- Calcular o valor monetário da taxa de administração para cada cotista recebido;
- Retornar os valores calculados em uma lista onde cada índice é um cotista;


## 🛠️ Instalação e Execução

### Opção 1: Usando Docker (Recomendado para garantir compatibilidade entre máquinas)

#### 1. Construir e executar com Docker Compose
```bash
docker-compose up --build -d
```
#### PS: Garanta estar no mesmo diretório do docker-compose.yml

### Opção 2: Instalação Local

#### 1. Instalar dependências
```bash
pip install -r requirements.txt
```
PS: Garanta estar no mesmo diretório do requirements.txt

#### 2. Executar a aplicação
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 3. Acessar a API
- **API**: http://localhost:8000
- **Documentação Swagger**: http://localhost:8000/docs

### 4. Rotas cadastradas
#### **Rota de Cálculo dos Valores Monetários**: POST http://localhost:8000/api/calcular-valores
É nesse endpoint que se envia o JSON no corpo da requisição, que deve ser do método POST, para que se obtenha os valores de resultado.

## ❓ Decisões Importantes ao Longo do Projeto
### Linguagem utilizada
Utilizei Python, pelos motivos listados a seguir:
- Ter sido a linguagem indicada no PDF recebido com a proposta do desafio;
- Possuir experiência na linguagem, que facilita o desenvolvimento do projeto.

### Estrutura do Projeto
Foi procurado um modelo que fosse compatível com os modelos já utilizados no mercado, sendo de fácil entendimento, manutenção, alteração, etc. Como o desafio não é extenso, não foi necessário adicionar maior complexidade à estruturação do projeto, logo, a estrutura foi pensado para estar bem posicionada quanto à critérios de simplicidade, praticidade e usabilidade de modo geral. 




