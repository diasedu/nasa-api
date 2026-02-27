# NASA API Python Wrapper

Este é um projeto Python que fornece uma interface simplificada para consumir as APIs públicas da NASA, permitindo acesso a dados astronômicos, imagens e informações espaciais de forma fácil e intuitiva.

**Nota:** Não tenho acesso ao arquivo `main.py` do seu sistema. Para que eu possa analisar e explicar seu conteúdo, compartilhe o código do arquivo comigo.
## Visão Geral
Este projeto fornece uma interface Python para interagir com as APIs públicas da NASA.

## Características
- Buscar dados astronômicos
- Acessar imagens e mídia
- Wrapper de API simples e intuitivo

## Instalação
```bash
pip install -r requirements.txt
```

## Uso
```python
from nasa_api import NasaAPI

api = NasaAPI(api_key="SUA_CHAVE_API")
/**
 * Recupera dados da API
 * 
 * @returns {Object} Objeto contendo os dados obtidos da API
 * @throws {Error} Lança erro caso a requisição falhe
 * 
 * @example
 * const data = api.get_data();
 * console.log(data);
 */
data = api.get_data()
```

## Configuração
1. Obtenha sua chave de API em [api.nasa.gov](https://api.nasa.gov)
2. Adicione-a às suas variáveis de ambiente ou arquivo de configuração

## Requisitos
- Python 3.8+
- Biblioteca requests

## Licença
MIT

