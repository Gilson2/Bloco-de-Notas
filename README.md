# 📝 Bloco de Notas

Um visualizador de arquivos de texto (`.txt`) desenvolvido em Python, inspirado no tradicional Bloco de Notas do Windows.

O aplicativo foi desenvolvido com foco em simplicidade, leveza e praticidade, oferecendo uma maneira rápida de abrir e visualizar arquivos de texto.

## ✨ Funcionalidades

- Abertura de arquivos `.txt`.
- Visualização do conteúdo de arquivos de texto.
- Interface simples e intuitiva.
- Aplicação leve e executada localmente.
- Disponibilizado também como executável para Windows.

## 🛠️ Tecnologias utilizadas

- **Python** – Desenvolvimento da aplicação.
- **PyInstaller** – Empacotamento e geração do executável Windows.

## 📂 Estrutura do projeto

```text
Bloco de Notas/
│
├── assets/                  # Recursos utilizados pela aplicação
│
├── build/                   # Arquivos temporários do PyInstaller
│   └── Bloco de Notas/
│
├── dist/                    # Arquivos finais da compilação
│   ├── Bloco de Notas.exe
│   └── arquivos auxiliares
│
├── bloco_de_not.py          # Código-fonte principal
├── Bloco de Notas.spec      # Configuração do PyInstaller
└── README.md
```

## 🚀 Como utilizar

### Opção 1 – Executável Windows

Para utilizar o aplicativo sem precisar executar o código Python:

1. Acesse a pasta `dist`.
2. Execute o arquivo `Bloco de Notas.exe`.
3. Utilize o aplicativo normalmente.

### Opção 2 – Executar pelo Python

**Pré-requisitos:**
- Python instalado no computador.

Clone o repositório:

```bash
git clone https://github.com/Gilson2/Bloco-de-Notas/
```

Entre na pasta:

```bash
cd "Bloco de Notas"
```

Execute a aplicação:

```bash
python bloco_de_not.py
```

## 🔨 Gerando o executável

Caso queira gerar novamente o executável, instale o PyInstaller:

```bash
pip install pyinstaller
```

Execute a configuração de compilação:

```bash
pyinstaller "Bloco de Notas.spec"
```

Após a compilação, o executável será disponibilizado na pasta `dist`.

## 🎯 Objetivo do projeto

Projeto desenvolvido como parte da minha jornada de aprendizado em Python, explorando o desenvolvimento de aplicações desktop e a distribuição de softwares por meio de executáveis Windows.

A proposta é oferecer uma alternativa simples e leve para a visualização de arquivos de texto.

## 👨‍💻 Autor

**Gilson Calixto**

Desenvolvedor de Software | Python | Automação

---

⭐ Gostou do projeto? Considere deixar uma estrela no repositório!
