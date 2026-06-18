# Usa a imagem oficial do Python 3.11 em sua versão slim, que é mais leve e certinha pra produção
FROM python:3.11-slim 
# Define o diretório de trabalho dentro do container como /app
WORKDIR /app 
# faz copia apenas do arquivo de dependências para o container, fazer isso separado do resto do código por causa do cache do docker
COPY requirements.txt . 
RUN pip install --no-cache-dir -r requirements.txt # instala as dependências listadas no requirements.txt, usando a flag --no-cache-dir para evitar o cache de pacotes e economizar espaço
# copia o restante do código da aplicação para o container
COPY . . 
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"] 
#CMD: É o comando principal que mantém o container vivo. 
# Mandamos o Uvicorn rodar o arquivo main.py que está na pasta app. 
# O "--host 0.0.0.0" permite que o container receba acessos externos (da sua máquina física).
# O "--reload" faz a API reiniciar automaticamente toda vez que você salvar um arquivo no VS Code.