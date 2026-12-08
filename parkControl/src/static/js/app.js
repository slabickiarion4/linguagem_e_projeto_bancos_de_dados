const API = "/api";
let toastTimer;

function showToast(message, error = false) {
  const toast = document.querySelector("#toast");
  if (!toast) return;
  toast.textContent = message;
  toast.classList.toggle("error", error);
  toast.classList.add("visible");
  window.clearTimeout(toastTimer);
  toastTimer = window.setTimeout(() => toast.classList.remove("visible"), 3600);
}

async function api(path, options = {}) {
  const response = await fetch(`${API}${path}`, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.erro || "Nao foi possivel concluir a operacao.");
  return data;
}

function dinheiro(valor) {
  return new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" }).format(Number(valor || 0));
}

function dataHora(valor) {
  if (!valor) return "—";
  return new Intl.DateTimeFormat("pt-BR", { dateStyle: "short", timeStyle: "short" }).format(new Date(valor));
}

function dataLocal(valor) {
  if (!valor) return "—";
  return new Intl.DateTimeFormat("pt-BR", { dateStyle: "short" }).format(new Date(valor));
}

function horaLocal(valor) {
  if (!valor) return "—";
  return new Intl.DateTimeFormat("pt-BR", { timeStyle: "short" }).format(new Date(valor));
}

function formatarDuracao(segundos) {
  const total = Math.max(0, Number(segundos) || 0);
  const dias = Math.floor(total / 86400);
  const horas = Math.floor((total % 86400) / 3600);
  const minutos = Math.floor((total % 3600) / 60);
  const resto = total % 60;
  const prefixo = dias ? `${dias}d ` : "";
  return `${prefixo}${String(horas).padStart(2, "0")}:${String(minutos).padStart(2, "0")}:${String(resto).padStart(2, "0")}`;
}

function escapeHtml(valor) {
  return String(valor ?? "").replace(/[&<>"']/g, (caractere) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[caractere]);
}

async function carregarDashboard() {
  const [dados, vagas] = await Promise.all([api("/dashboard"), api("/vagas")]);
  document.querySelector("#dash-capacity").textContent = dados.capacidade;
  document.querySelector("#dash-occupied").textContent = dados.vagas_ocupadas;
  document.querySelector("#dash-available").textContent = dados.vagas_disponiveis;
  document.querySelector("#dash-rate").textContent = `${dados.taxa_ocupacao}% de ocupacao`;
  document.querySelector("#dash-revenue").textContent = dinheiro(dados.faturamento_dia);
  document.querySelector("#dash-cars").textContent = dados.carros_estacionados;
  document.querySelector("#dash-motos").textContent = dados.motos_estacionadas;
  document.querySelector("#dash-occupancy-bar").style.width = `${dados.taxa_ocupacao}%`;
  document.querySelector("#dash-available-bar").style.width = `${dados.vagas_disponiveis / dados.capacidade * 100}%`;
  document.querySelector("#dashboard-spaces").innerHTML = vagas.map((vaga) => cardVaga(vaga, true)).join("");
}

function cardVaga(vaga, compacto = false) {
  const veiculo = vaga.veiculo;
  return `<article class="space-card ${vaga.ocupada ? "occupied" : ""} ${compacto ? "" : ""}">
    <div>Vaga ${String(vaga.numero).padStart(2, "0")}<i class="space-status ${vaga.ocupada ? "busy" : "free"}"></i></div>
    <small>${vaga.ocupada ? escapeHtml(veiculo.tipo) : "Disponivel"}</small>
    ${vaga.ocupada ? `<div class="space-plate">${escapeHtml(veiculo.placa)}</div>` : ""}
  </article>`;
}

async function carregarVagas() {
  const vagas = await api("/vagas");
  const ocupadas = vagas.filter((vaga) => vaga.ocupada).length;
  document.querySelector("#spaces-summary").textContent = `${ocupadas} ocupadas • ${vagas.length - ocupadas} disponiveis • ${vagas.length} vagas no total`;
  document.querySelector("#spaces-grid").innerHTML = vagas.map((vaga) => cardVaga(vaga)).join("");
}

async function enviarEntrada(evento) {
  evento.preventDefault();
  const formulario = evento.currentTarget;
  const dados = Object.fromEntries(new FormData(formulario).entries());
  try {
    const resultado = await api("/entrada", { method: "POST", body: JSON.stringify(dados) });
    showToast(`Entrada registrada na vaga ${String(resultado.veiculo.vaga).padStart(2, "0")}.`);
    formulario.reset();
    window.setTimeout(() => { window.location.href = "/vagas"; }, 800);
  } catch (erro) {
    showToast(erro.message, true);
  }
}

function montarPrevia(dados) {
  const painel = document.querySelector("#exit-preview");
  painel.dataset.placa = dados.placa;
  painel.innerHTML = `<div class="receipt-header"><div class="receipt-title"><span class="receipt-check">✓</span><div><h2>Confira os dados da saida</h2><p class="muted">Confirme para registrar a movimentacao e liberar a vaga.</p></div></div><span class="type-badge type-${escapeHtml(dados.tipo)}">${escapeHtml(dados.tipo)}</span></div>
  <div class="receipt-grid">
    <div class="receipt-item"><small>Placa</small><strong>${escapeHtml(dados.placa)}</strong></div>
    <div class="receipt-item"><small>Vaga</small><strong>${String(dados.vaga).padStart(2, "0")}</strong></div>
    <div class="receipt-item"><small>Entrada</small><strong>${dataHora(dados.horario_entrada)}</strong></div>
    <div class="receipt-item"><small>Saida prevista</small><strong>${dataHora(dados.horario_saida)}</strong></div>
    <div class="receipt-item"><small>Tempo de permanencia</small><strong>${escapeHtml(dados.tempo_permanencia)}</strong></div>
  </div>
  <div class="receipt-total"><span>Valor calculado</span><strong>${dinheiro(dados.valor)}</strong></div>
  <div class="receipt-actions"><button class="button button-secondary" type="button" data-action="cancel-exit">Cancelar</button><button class="button button-primary" type="button" data-action="confirm-exit">Confirmar saida <span>→</span></button></div>`;
  painel.classList.remove("hidden");
  painel.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

async function buscarPreviaSaida(evento) {
  evento.preventDefault();
  const placa = document.querySelector("#exit-plate").value.trim();
  try {
    montarPrevia(await api("/saida/previa", { method: "POST", body: JSON.stringify({ placa }) }));
  } catch (erro) {
    document.querySelector("#exit-preview").classList.add("hidden");
    showToast(erro.message, true);
  }
}

async function confirmarSaida() {
  const painel = document.querySelector("#exit-preview");
  const placa = painel.dataset.placa;
  try {
    const resultado = await api("/saida", { method: "POST", body: JSON.stringify({ placa }) });
    const registro = resultado.registro;
    painel.innerHTML = `<div class="receipt-header"><div class="receipt-title"><span class="receipt-check">✓</span><div><h2>Saida registrada</h2><p class="muted">A vaga ${String(registro.vaga).padStart(2, "0")} foi liberada.</p></div></div><span class="type-badge type-${escapeHtml(registro.tipo)}">${escapeHtml(registro.tipo)}</span></div>
    <div class="receipt-grid"><div class="receipt-item"><small>Placa</small><strong>${escapeHtml(registro.placa_saida)}</strong></div><div class="receipt-item"><small>Vaga</small><strong>${String(registro.vaga).padStart(2, "0")}</strong></div><div class="receipt-item"><small>Entrada</small><strong>${dataHora(registro.horario_entrada)}</strong></div><div class="receipt-item"><small>Saida</small><strong>${dataHora(registro.horario_saida)}</strong></div><div class="receipt-item"><small>Permanencia</small><strong>${formatarDuracao(registro.duracao_segundos)}</strong></div></div>
    <div class="receipt-total"><span>Valor pago</span><strong>${dinheiro(registro.valor)}</strong></div>`;
    document.querySelector("#exit-form").reset();
    showToast("Saida registrada e vaga liberada.");
  } catch (erro) {
    showToast(erro.message, true);
  }
}

async function carregarVeiculos(pesquisa = "") {
  const tbody = document.querySelector("#vehicles-body");
  try {
    const veiculos = await api(`/veiculos${pesquisa ? `?placa=${encodeURIComponent(pesquisa)}` : ""}`);
    document.querySelector("#vehicles-count").textContent = `${veiculos.length} veiculo${veiculos.length === 1 ? "" : "s"} estacionado${veiculos.length === 1 ? "" : "s"}`;
    if (!veiculos.length) {
      tbody.innerHTML = '<tr><td colspan="6" class="empty-cell">Nenhum veiculo estacionado encontrado.</td></tr>';
      return;
    }
    tbody.innerHTML = veiculos.map((veiculo, indice) => `<tr>
      <td><span class="plate-badge">${escapeHtml(veiculo.placa)}</span></td>
      <td><span class="type-badge type-${escapeHtml(veiculo.tipo)}">${escapeHtml(veiculo.tipo)}</span></td>
      <td>Vaga ${String(veiculo.vaga).padStart(2, "0")}</td><td>${dataLocal(veiculo.horario_entrada)}</td><td>${horaLocal(veiculo.horario_entrada)}</td>
      <td><button class="table-action" data-action="details" data-index="${indice}">Detalhes</button><button class="table-action" data-action="change-plate" data-plate="${escapeHtml(veiculo.placa)}">Alterar placa</button></td>
      </tr><tr class="details-row hidden" data-details="${indice}"><td colspan="6">Placa ${escapeHtml(veiculo.placa)} • ${escapeHtml(veiculo.tipo)} • Entrada ${dataHora(veiculo.horario_entrada)} • Vaga ${String(veiculo.vaga).padStart(2, "0")}</td></tr>`).join("");
    tbody.dataset.vehicles = JSON.stringify(veiculos);
  } catch (erro) {
    tbody.innerHTML = `<tr><td colspan="6" class="empty-cell">${escapeHtml(erro.message)}</td></tr>`;
  }
}

function abrirAlteracaoPlaca(placaAtual) {
  document.querySelector("#plate-current").value = placaAtual;
  document.querySelector("#plate-new").value = "";
  document.querySelector("#plate-modal").classList.remove("hidden");
  document.querySelector("#plate-new").focus();
}

function fecharAlteracaoPlaca() {
  document.querySelector("#plate-modal").classList.add("hidden");
}

async function atualizarPlaca(evento) {
  evento.preventDefault();
  const placaAtual = document.querySelector("#plate-current").value;
  const placaNova = document.querySelector("#plate-new").value.trim();
  try {
    const resultado = await api("/veiculos/placa", { method: "PUT", body: JSON.stringify({ placa_atual: placaAtual, placa_nova: placaNova }) });
    fecharAlteracaoPlaca();
    showToast(`Placa atualizada para ${resultado.veiculo.placa}.`);
    await carregarVeiculos(document.querySelector("#vehicle-query").value.trim());
  } catch (erro) {
    showToast(erro.message, true);
  }
}

async function carregarHistorico() {
  const registros = await api("/historico");
  document.querySelector("#history-count").textContent = registros.length === 1
    ? "1 movimentacao registrada"
    : `${registros.length} movimentacoes registradas`;
  const tbody = document.querySelector("#history-body");
  if (!registros.length) {
    tbody.innerHTML = '<tr><td colspan="7" class="empty-cell">Ainda nao ha movimentacoes registradas.</td></tr>';
    return;
  }
  tbody.innerHTML = registros.map((registro) => `<tr>
    <td><span class="plate-badge">${escapeHtml(registro.placa_saida || registro.placa)}</span>${registro.placa_saida && registro.placa_saida !== registro.placa ? `<small class="plate-history">Entrada: ${escapeHtml(registro.placa)}</small>` : ""}</td>
    <td><span class="type-badge type-${escapeHtml(registro.tipo)}">${escapeHtml(registro.tipo)}</span></td>
    <td>Vaga ${String(registro.vaga).padStart(2, "0")}</td><td>${dataHora(registro.horario_entrada)}</td><td>${registro.horario_saida ? dataHora(registro.horario_saida) : '<span class="status-pill">Em andamento</span>'}</td>
    <td>${registro.duracao_segundos == null ? "—" : escapeHtml(formatarDuracao(registro.duracao_segundos))}</td><td>${registro.valor == null ? "—" : dinheiro(registro.valor)}</td>
  </tr>`).join("");
}

async function carregarRelatorio(data = "") {
  const query = data ? `?data=${encodeURIComponent(data)}` : "";
  const relatorio = await api(`/relatorio${query}`);
  document.querySelector("#report-total").textContent = dinheiro(relatorio.faturamento);
  document.querySelector("#report-day").textContent = dinheiro(relatorio.faturamento_dia);
  document.querySelector("#report-count").textContent = relatorio.saidas_dia;
  document.querySelector("#report-occupancy").textContent = `${relatorio.taxa_ocupacao}%`;
  document.querySelector("#report-cars-total").textContent = dinheiro(relatorio.faturamento_carros);
  document.querySelector("#report-motos-total").textContent = dinheiro(relatorio.faturamento_motos);
  document.querySelector("#report-cars-day").textContent = `Na data selecionada: ${dinheiro(relatorio.faturamento_dia_carros)}`;
  document.querySelector("#report-motos-day").textContent = `Na data selecionada: ${dinheiro(relatorio.faturamento_dia_motos)}`;
  document.querySelector("#report-day-label").textContent = data ? `Na data ${dataLocal(`${data}T12:00:00`)}` : "Hoje";
}

async function carregarTarifas() {
  const tarifas = await api("/configuracoes");
  const campoCarro = document.querySelector("#rate-car");
  const campoMoto = document.querySelector("#rate-moto");
  if (campoCarro) campoCarro.value = tarifas.carro;
  if (campoMoto) campoMoto.value = tarifas.moto;
  document.querySelectorAll("[data-rate]").forEach((item) => {
    item.textContent = dinheiro(tarifas[item.dataset.rate]);
  });
}

async function salvarTarifas(evento) {
  evento.preventDefault();
  const carro = Number(document.querySelector("#rate-car").value);
  const moto = Number(document.querySelector("#rate-moto").value);
  try {
    await api("/configuracoes", { method: "PUT", body: JSON.stringify({ carro, moto }) });
    showToast("Tarifas atualizadas com sucesso.");
  } catch (erro) {
    showToast(erro.message, true);
  }
}

function iniciar() {
  const pagina = document.body.dataset.page;
  const loaders = {
    dashboard: carregarDashboard,
    vagas: carregarVagas,
    veiculos: () => carregarVeiculos(),
    historico: carregarHistorico,
    financeiro: () => carregarRelatorio(),
    configuracoes: carregarTarifas,
    entrada: carregarTarifas,
  };
  if (loaders[pagina]) loaders[pagina]().catch((erro) => showToast(erro.message, true));

  document.querySelector("#entry-form")?.addEventListener("submit", enviarEntrada);
  document.querySelector("#exit-form")?.addEventListener("submit", buscarPreviaSaida);
  document.querySelector("#exit-preview")?.addEventListener("click", (evento) => {
    const acao = evento.target.closest("[data-action]")?.dataset.action;
    if (acao === "confirm-exit") confirmarSaida();
    if (acao === "cancel-exit") document.querySelector("#exit-preview").classList.add("hidden");
  });
  document.querySelector("#vehicle-search")?.addEventListener("submit", (evento) => {
    evento.preventDefault();
    carregarVeiculos(document.querySelector("#vehicle-query").value.trim());
  });
  document.querySelector("#vehicle-query")?.addEventListener("input", (evento) => {
    if (!evento.target.value) carregarVeiculos();
  });
  document.querySelector("#vehicles-body")?.addEventListener("click", (evento) => {
    const botao = evento.target.closest("[data-action]");
    if (!botao) return;
    if (botao.dataset.action === "change-plate") abrirAlteracaoPlaca(botao.dataset.plate);
    if (botao.dataset.action === "details") {
      document.querySelector(`[data-details="${botao.dataset.index}"]`)?.classList.toggle("hidden");
    }
  });
  document.querySelector("#plate-form")?.addEventListener("submit", atualizarPlaca);
  document.querySelector("#plate-modal-close")?.addEventListener("click", fecharAlteracaoPlaca);
  document.querySelector("#plate-modal-cancel")?.addEventListener("click", fecharAlteracaoPlaca);
  document.querySelector("#plate-modal")?.addEventListener("click", (evento) => {
    if (evento.target.id === "plate-modal") fecharAlteracaoPlaca();
  });
  document.querySelector("#report-date")?.addEventListener("change", (evento) => {
    carregarRelatorio(evento.target.value).catch((erro) => showToast(erro.message, true));
  });
  const dataRelatorio = document.querySelector("#report-date");
  if (dataRelatorio) {
    const agora = new Date();
    dataRelatorio.value = `${agora.getFullYear()}-${String(agora.getMonth() + 1).padStart(2, "0")}-${String(agora.getDate()).padStart(2, "0")}`;
  }
  document.querySelector("#rates-form")?.addEventListener("submit", salvarTarifas);
}

document.addEventListener("DOMContentLoaded", iniciar);
