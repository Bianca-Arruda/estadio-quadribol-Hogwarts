# Estádio de Quadribol de Hogwarts

<p align="center">   
  Projeto de Computação Gráfica desenvolvido em Python e OpenGL, com a criação de um estádio tridimensional inspirado no universo de Harry Potter.
</p>

<p align="center">   
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />   
  <img src="https://img.shields.io/badge/OpenGL-5586A4?style=for-the-badge&logo=opengl&logoColor=white" />   
  <img src="https://img.shields.io/badge/Pygame-99CC00?style=for-the-badge&logo=pygame&logoColor=white" /> 
</p>

---

## Demonstração

<p align="center">
&#x20; <img src="docs/images/stadium.gif" alt="Demonstração do estádio de Quadribol" width="800">
</p>

<p align="center">
&#x20; <em>Estádio tridimensional com elementos animados.</em>
</p>

## Captura de tela

<p align="center">
&#x20; <img src="docs/images/stadium-screenshot.png" alt="Captura de tela do estádio de Quadribol" width="800">
</p>

## Sobre o projeto

O projeto consiste na criação de uma representação tridimensional de um estádio de Quadribol inspirado em Hogwarts, utilizando Python e OpenGL.

O cenário foi construído com primitivas geométricas e transformações gráficas para representar o campo, as arquibancadas, as torres e os elementos do ambiente. As arquibancadas possuem cores inspiradas nas quatro casas de Hogwarts, e o cenário também conta com árvores e colinas.

Além da construção do estádio, foram desenvolvidas animações para o Pomo de Ouro e para o Apanhador, que se movimenta em sua direção. O usuário também pode controlar a câmera para observar o ambiente por diferentes ângulos e distâncias.

## Funcionalidades

- Campo de Quadribol em formato oval, com marcações e aros de gol.
- Arquibancadas em diferentes níveis, com cores inspiradas nas quatro casas de Hogwarts.
- Torres com telhados pontiagudos ao redor do estádio.
- Cenário externo com árvores e colinas.
- Pomo de Ouro com asas animadas e efeito luminoso.
- Apanhador representado com vestes de Quadribol, óculos, cachecol e vassoura.
- Animação de perseguição entre o Apanhador e o Pomo de Ouro.
- Câmera interativa com controles de rotação, inclinação, movimentação e zoom.

## Tecnologias utilizadas

| Tecnologia    | Utilização                                                       |
| ------------- | ---------------------------------------------------------------- |
| Python 3.13.7 | Linguagem utilizada no desenvolvimento do projeto.               |
| PyOpenGL      | Integração do Python com a API gráfica OpenGL.                   |
| OpenGL GLU    | Recursos para projeção, câmera e construção de superfícies.      |
| Pygame        | Criação da janela, tratamento de eventos e atualização da cena.  |
| Math          | Cálculos matemáticos e trigonométricos utilizados nas animações. |
| Random        | Geração de variações e distribuição de elementos do cenário.     |

## Instalação e execução

### Pré-requisitos

- Python 3.13.7.
- Drivers gráficos compatíveis com OpenGL.
- Git, caso queira clonar o repositório.

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
cd NOME-DO-REPOSITORIO
```

### 2. Crie um ambiente virtual

No Windows, execute:

```powershell
python -m venv .venv
```

### 3. Ative o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instale as dependências

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Execute o projeto

```bash
python main.py
```

## Controles

| Tecla ou entrada | Ação                                        |
| ---------------- | ------------------------------------------- |
| ↑ / ↓            | Movimenta o alvo da câmera verticalmente.   |
| ← / →            | Movimenta o alvo da câmera horizontalmente. |
| W / S            | Aproxima ou afasta a câmera.                |
| A / D            | Gira a câmera horizontalmente.              |
| Q / E            | Ajusta a inclinação vertical da câmera.     |
| Scroll do mouse  | Ajusta o zoom.                              |

## Conceitos de Computação Gráfica aplicados

Durante o desenvolvimento, foram utilizados conceitos fundamentais de Computação Gráfica:

- **Modelagem geométrica:** construção de objetos tridimensionais utilizando primitivas como esferas e cilindros.
- **Transformações geométricas:** aplicação de translação, rotação e escala com `glTranslatef`, `glRotatef` e `glScalef`.
- **Pilha de matrizes:** utilização de `glPushMatrix` e `glPopMatrix` para organizar as transformações dos objetos.
- **Projeção em perspectiva:** uso de `gluPerspective` para representar profundidade na cena.
- **Câmera virtual:** configuração da visualização por meio de vetores e da função `gluLookAt`.
- **Animação:** movimentação dos elementos utilizando funções trigonométricas e interpolação.
- **Transformações hierárquicas:** organização das partes de objetos compostos, como o personagem, suas vestes e a vassoura.
- **Interação:** captura de eventos do teclado e do mouse para controlar a visualização do cenário.

## Referência

SONG, Ho Ahn. *OpenGL Tutorials*. Disponível em: [https://www.songho.ca/opengl/](https://www.songho.ca/opengl/). Acesso em: 3 fev. 2026.

## Autoria

**Bianca Ribeiro Vidal de Arruda**

Projeto acadêmico desenvolvido para a aplicação prática de conceitos de Computação Gráfica, com cenário inspirado no universo de Harry Potter.
