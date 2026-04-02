# Previsão de Temperatura com Machine Learning

Projeto simples de previsão de temperatura utilizando **Python**, **SQLite** e **PyTorch**. 


## Objetivo

Criar um projeto para previsão climática com Machine Learning, a fins de estudo. Até o momento implementei apenas
uma versão simploria da previsão de temperatura.

### No futuro
* Umidade
* Pressão
* Outras variáveis climáticas

---

## Modelo

O modelo utilizado é uma rede neural do tipo **MLP (Multi-Layer Perceptron)** implementada em PyTorch.

Exemplo de arquitetura:

```python
nn.Sequential(
    nn.Linear(input_size, 32),
    nn.ReLU(),
    nn.Linear(32, 1)
)
```


