const API_BASE = "https://dog.ceo/api";

const formPesquisa = document.querySelector("#formPesquisaRaca");
const campoPesquisa = document.querySelector("#pesquisaRaca");
const resultados = document.querySelector("#resultadosRaca");
const fotoCachorro = document.querySelector("#fotoCachorro");
const btnNovaFoto = document.querySelector("#btnNovaFoto");
const btnCuriosidade = document.querySelector("#btnCuriosidade");
const curiosidade = document.querySelector("#curiosidade");

let listaRacas = [];

function formatarNome(nome) {
  return nome
    .replace(/[-_]/g, " ")
    .replace(/\b\w/g, (letra) => letra.toUpperCase());
}

function normalizarNome(nome) {
  return nome
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
}

async function carregarRacas() {
  try {
    const resposta = await fetch(`${API_BASE}/breeds/list/all`);
    if (!resposta.ok) {
      throw new Error("Não foi possível carregar a lista de raças.");
    }

    const dados = await resposta.json();
    if (dados.status !== "success") {
      throw new Error("A API não retornou a lista de raças.");
    }

    listaRacas = [];

    Object.entries(dados.message).forEach(([raca, subracas]) => {
      if (subracas.length === 0) {
        listaRacas.push({ raca, subraca: null, nome: raca });
        return;
      }

      subracas.forEach((subraca) => {
        listaRacas.push({
          raca,
          subraca,
          nome: `${subraca} ${raca}`,
        });
      });
    });
  } catch (erro) {
    resultados.innerHTML = `<p class="erro">${erro.message}</p>`;
  }
}

function encontrarRacas(termo) {
  const termoNormalizado = normalizarNome(termo);
  if (!termoNormalizado) return [];

  return listaRacas
    .filter((item) => {
      const nomeNormalizado = normalizarNome(item.nome);
      const racaNormalizada = normalizarNome(item.raca);
      return (
        nomeNormalizado.includes(termoNormalizado) ||
        racaNormalizada.includes(termoNormalizado)
      );
    })
    .slice(0, 12);
}

async function buscarFoto(raca, subraca = null) {
  const caminho = subraca
    ? `breed/${raca}/${subraca}/images/random`
    : `breed/${raca}/images/random`;

  const resposta = await fetch(`${API_BASE}/${caminho}`);
  if (!resposta.ok) {
    throw new Error("Não foi possível buscar a foto.");
  }

  const dados = await resposta.json();
  if (dados.status !== "success") {
    throw new Error("A foto não foi encontrada.");
  }

  return dados.message;
}

async function pesquisarRaca(evento) {
  evento.preventDefault();

  const termo = campoPesquisa.value.trim();
  if (!termo) {
    resultados.innerHTML = '<p class="erro">Digite o nome de uma raça.</p>';
    campoPesquisa.focus();
    return;
  }

  if (listaRacas.length === 0) {
    resultados.innerHTML =
      '<p class="erro">A lista de raças ainda está carregando.</p>';
    return;
  }

  const racasEncontradas = encontrarRacas(termo);

  if (racasEncontradas.length === 0) {
    resultados.innerHTML =
      '<p class="erro">Nenhuma raça encontrada. Tente outro nome.</p>';
    return;
  }

  resultados.innerHTML = "<p>Carregando fotos...</p>";

  const resultadosComFoto = await Promise.all(
    racasEncontradas.map(async (item) => {
      try {
        return {
          ...item,
          foto: await buscarFoto(item.raca, item.subraca),
        };
      } catch {
        return { ...item, foto: null };
      }
    }),
  );

  resultados.innerHTML = resultadosComFoto
    .map((item) => {
      const nome = formatarNome(item.nome);
      const foto = item.foto
        ? `<img src="${item.foto}" alt="Foto de um cachorro da raça ${nome}" />`
        : '<p class="erro">Foto indisponível.</p>';

      return `
        <article class="resultado-raca">
          ${foto}
          <div>
            <h3>${nome}</h3>
            <p>Raça encontrada na API Dog CEO.</p>
          </div>
        </article>
      `;
    })
    .join("");
}

async function mostrarOutraFoto() {
  try {
    fotoCachorro.alt = "Carregando foto de cachorro";
    const resposta = await fetch(`${API_BASE}/breeds/image/random`);
    if (!resposta.ok) throw new Error();

    const dados = await resposta.json();
    if (dados.status !== "success") throw new Error();

    fotoCachorro.src = dados.message;
    fotoCachorro.alt = "Um cachorro";
  } catch {
    fotoCachorro.alt = "Não foi possível carregar a foto";
  }
}

async function mostrarCuriosidade() {
  try {
    curiosidade.textContent = "Carregando curiosidade...";
    const resposta = await fetch("https://dogapi.dog/api/v2/facts?limit=1");
    if (!resposta.ok) throw new Error();

    const dados = await resposta.json();
    curiosidade.textContent =
      dados.data?.[0]?.attributes?.body ||
      "Não foi possível carregar a curiosidade.";
  } catch {
    curiosidade.textContent = "Não foi possível carregar a curiosidade.";
  }
}

formPesquisa.addEventListener("submit", pesquisarRaca);
btnNovaFoto.addEventListener("click", mostrarOutraFoto);
btnCuriosidade.addEventListener("click", mostrarCuriosidade);

carregarRacas();
mostrarOutraFoto();
