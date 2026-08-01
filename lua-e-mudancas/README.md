# Lua & Mudanças

Aplicação web privada para consultar ciclos lunares, contactos ao mapa natal, trânsitos de médio prazo, compatibilidades e um diário de mudanças.

## A forma mais fácil: usar online

Não é necessário perceber de Git, instalar programas ou criar uma conta.

1. Abre a página **Lua & Mudanças**: `https://andiemeir.github.io/My-learning-experiences-/lua-e-mudancas/`.
2. Preenche o primeiro formulário com o teu nome ou pseudónimo, data, hora e local de nascimento.
3. Usa os separadores **Consulta**, **Pessoas**, **Compatibilidades**, **Diário** e **Padrões**.
4. Em **Os meus dados**, escolhe regularmente **Exportar tudo** para guardares uma cópia de segurança.

Se o endereço ainda mostrar uma página de erro, significa que a publicação no GitHub Pages ainda não foi ativada ou que esta alteração ainda não foi integrada no branch `main`.

Na primeira visita, a aplicação pede os dados do perfil principal. Depois é possível:

- consultar qualquer data;
- adicionar pessoas e comparar dois mapas;
- guardar acontecimentos no diário;
- observar padrões nos registos;
- exportar e importar uma cópia de segurança.

## Alternativa sem Git: descarregar um ZIP

Para usar a aplicação no computador sem Git:

1. Abre o repositório no GitHub.
2. Carrega no botão verde **Code**.
3. Escolhe **Download ZIP**.
4. Abre a pasta de transferências e extrai o ficheiro ZIP.
5. Entra na pasta `lua-e-mudancas`.
6. Faz duplo clique em `index.html`.

É importante manter `index.html`, `styles.css`, `app.js` e `astronomy.browser.min.js` juntos na mesma pasta.

## Primeiros passos dentro da aplicação

1. Cria o teu **perfil principal**.
2. Em **Pessoas**, acrescenta familiares, amigos, relações ou colegas.
3. Em **Compatibilidades**, escolhe duas pessoas diferentes.
4. Em **Consulta**, seleciona uma data e um tema.
5. Em **Diário**, regista acontecimentos e mudanças.
6. Em **Padrões**, consulta o resumo depois de teres vários registos.

Os dados não acompanham automaticamente a pessoa quando muda de navegador ou de computador. Para os transportar, usa **Exportar tudo** e depois **Importar cópia** no outro navegador.

## Privacidade

O repositório contém apenas o código da aplicação. Não inclui nomes, datas de nascimento, locais ou diários pessoais. Os dados introduzidos ficam no armazenamento local do navegador e não são enviados para o GitHub.

Ao limpar os dados do navegador, os perfis e registos podem ser apagados. É aconselhável usar regularmente **Exportar tudo**.

## Cálculos e limites

As posições planetárias são calculadas localmente com Astronomy Engine. A aplicação usa zodíaco tropical e UTC indicado pelo utilizador. Nesta versão, casas e Ascendente não são calculados porque exigem coordenadas geográficas e tratamento rigoroso do fuso horário histórico.

As leituras são simbólicas e destinam-se a reflexão pessoal. Não substituem aconselhamento médico, jurídico, financeiro ou psicológico.

## Ativar a página pública no GitHub

Esta parte só precisa de ser feita uma vez pela proprietária do repositório, depois de a alteração entrar no branch `main`:

1. Abre o repositório no GitHub e entra em **Settings**.
2. Na barra lateral, escolhe **Pages**.
3. Em **Build and deployment**, seleciona **Deploy from a branch**.
4. Escolhe o branch `main` e a pasta `/(root)`.
5. Carrega em **Save**.
6. Aguarda alguns minutos e abre `https://andiemeir.github.io/My-learning-experiences-/lua-e-mudancas/`.

Consulta também a [documentação oficial do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Para quem usa Git

```text
git clone https://github.com/andiemeir/My-learning-experiences-.git
cd My-learning-experiences-/lua-e-mudancas
```

Depois, abre `index.html` num navegador. A aplicação é estática e não precisa de instalação, compilação ou base de dados.

## Estrutura

- `index.html` — interface da aplicação;
- `styles.css` — apresentação visual;
- `app.js` — cálculos, diário, perfis e compatibilidades;
- `astronomy.browser.min.js` — Astronomy Engine, licença MIT incluída no ficheiro.

Não é necessário instalar programas nem criar uma base de dados.
