/* ─── Auth ─────────────────────────────────────────────────── */
function getToken() { return localStorage.getItem('erp_token'); }
function setToken(t) { localStorage.setItem('erp_token', t); }
function clearToken() { localStorage.removeItem('erp_token'); }

function checkAuth() {
  if (!getToken()) window.location.href = '/login';
}

function logout() {
  clearToken();
  window.location.href = '/login';
}

function loadUserName() {
  const el = document.getElementById('sidebar-user-name');
  if (!el) return;
  // display a placeholder; a real app would decode the JWT
  el.textContent = 'Usuário logado';
}

/* ─── API helper ───────────────────────────────────────────── */
async function apiFetch(endpoint, options = {}) {
  const headers = {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${getToken()}`,
    ...(options.headers || {})
  };
  const res = await fetch(endpoint, { ...options, headers });
  if (res.status === 401) {
    clearToken();
    window.location.href = '/login';
    return null;
  }
  return res;
}

/* ─── Toast notifications ──────────────────────────────────── */
function showToast(type, msg) {
  const container = document.getElementById('toast-container');
  if (!container) return;
  const id = 'toast-' + Date.now();
  const color = type === 'success' ? 'bg-success' : type === 'danger' ? 'bg-danger' : 'bg-warning';
  container.insertAdjacentHTML('beforeend', `
    <div id="${id}" class="toast align-items-center text-white ${color} border-0 show" role="alert">
      <div class="d-flex">
        <div class="toast-body">${msg}</div>
        <button type="button" class="btn-close btn-close-white me-2 m-auto" onclick="document.getElementById('${id}').remove()"></button>
      </div>
    </div>
  `);
  setTimeout(() => { const el = document.getElementById(id); if (el) el.remove(); }, 3500);
}

/* ─── Sidebar toggle (mobile) ──────────────────────────────── */
function toggleSidebar() {
  document.getElementById('sidebar').classList.toggle('open');
}

/* ─── Format helpers ───────────────────────────────────────── */
function formatMoney(v) {
  return 'R$ ' + Number(v).toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
function formatDate(iso) {
  if (!iso) return '—';
  return new Date(iso).toLocaleString('pt-BR', { dateStyle: 'short', timeStyle: 'short' });
}

/* ═══════════════════════════════════════════════════════════
   DASHBOARD
═══════════════════════════════════════════════════════════ */
async function loadDashboard() {
  const [revenue, lowStock, topProducts] = await Promise.all([
    apiFetch('/api/dashboard/revenue').then(r => r && r.json()),
    apiFetch('/api/dashboard/low-stock').then(r => r && r.json()),
    apiFetch('/api/dashboard/top-products').then(r => r && r.json()),
  ]);

  if (revenue) {
    document.getElementById('faturamento').textContent = formatMoney(revenue.faturamento_total);
    document.getElementById('num-vendas').textContent = revenue.numero_de_vendas;
  }

  if (lowStock) {
    document.getElementById('estoque-baixo-count').textContent = lowStock.length;
    const el = document.getElementById('estoque-baixo-list');
    if (lowStock.length === 0) {
      el.innerHTML = '<p class="text-success text-center py-2 mb-0"><i class="bi bi-check-circle"></i> Nenhum alerta de estoque</p>';
    } else {
      el.innerHTML = lowStock.map(p => `
        <div class="top-item">
          <span>${p.nome}</span>
          <span class="badge badge-stock-low px-2 py-1 rounded">${p.quantidade_estoque} un</span>
        </div>
      `).join('');
    }
  }

  if (topProducts) {
    const topEl = document.getElementById('top-produtos-list');
    if (topProducts.length === 0) {
      topEl.innerHTML = '<p class="text-muted text-center py-2 mb-0">Sem vendas registradas</p>';
      document.getElementById('top-produto').textContent = '—';
    } else {
      document.getElementById('top-produto').textContent = topProducts[0].nome;
      topEl.innerHTML = topProducts.map((p, i) => `
        <div class="top-item">
          <div class="d-flex align-items-center">
            <div class="top-item-rank">${i + 1}</div>
            <span>${p.nome}</span>
          </div>
          <span class="text-muted">${p.total_vendido} vendidos</span>
        </div>
      `).join('');
    }
  }
}

/* ═══════════════════════════════════════════════════════════
   PRODUCTS
═══════════════════════════════════════════════════════════ */
let _products = [];
let _deleteProductId = null;

async function loadProducts() {
  const res = await apiFetch('/api/products/');
  if (!res) return;
  _products = await res.json();
  renderProducts(_products);
}

function renderProducts(list) {
  const tbody = document.getElementById('products-body');
  if (!tbody) return;
  if (list.length === 0) {
    tbody.innerHTML = '<tr><td colspan="6" class="text-center text-muted py-4">Nenhum produto cadastrado</td></tr>';
    return;
  }
  tbody.innerHTML = list.map(p => `
    <tr>
      <td>${p.id}</td>
      <td><strong>${p.nome}</strong>${p.descricao ? `<br><small class="text-muted">${p.descricao}</small>` : ''}</td>
      <td>${p.categoria || '<span class="text-muted">—</span>'}</td>
      <td>${formatMoney(p.preco)}</td>
      <td>
        <span class="badge px-2 py-1 rounded ${p.quantidade_estoque <= 5 ? 'badge-stock-low' : 'badge-stock-ok'}">
          ${p.quantidade_estoque} un
        </span>
      </td>
      <td class="text-end">
        <button class="btn btn-sm btn-outline-primary me-1" onclick="editProduct(${p.id})">
          <i class="bi bi-pencil"></i>
        </button>
        <button class="btn btn-sm btn-outline-danger" onclick="askDeleteProduct(${p.id}, '${p.nome.replace(/'/g, "\\'")}')">
          <i class="bi bi-trash3"></i>
        </button>
      </td>
    </tr>
  `).join('');
}

function filterTable() {
  const q = document.getElementById('search-input').value.toLowerCase();
  if (document.getElementById('products-body')) {
    renderProducts(_products.filter(p =>
      p.nome.toLowerCase().includes(q) ||
      (p.categoria || '').toLowerCase().includes(q)
    ));
  }
  if (document.getElementById('customers-body')) {
    renderCustomers(_customers.filter(c =>
      c.nome.toLowerCase().includes(q) ||
      (c.email || '').toLowerCase().includes(q) ||
      (c.telefone || '').toLowerCase().includes(q)
    ));
  }
}

const _productModal = () => bootstrap.Modal.getOrCreateInstance(document.getElementById('product-modal'));

function openProductModal() {
  document.getElementById('modal-title').textContent = 'Novo Produto';
  document.getElementById('product-id').value = '';
  ['p-nome', 'p-preco', 'p-estoque', 'p-categoria', 'p-descricao'].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.value = id === 'p-estoque' ? '0' : '';
  });
  _productModal().show();
}

function editProduct(id) {
  const p = _products.find(x => x.id === id);
  if (!p) return;
  document.getElementById('modal-title').textContent = 'Editar Produto';
  document.getElementById('product-id').value = p.id;
  document.getElementById('p-nome').value = p.nome;
  document.getElementById('p-preco').value = p.preco;
  document.getElementById('p-estoque').value = p.quantidade_estoque;
  document.getElementById('p-categoria').value = p.categoria || '';
  document.getElementById('p-descricao').value = p.descricao || '';
  _productModal().show();
}

async function saveProduct() {
  const id = document.getElementById('product-id').value;
  const nome = document.getElementById('p-nome').value.trim();
  const preco = parseFloat(document.getElementById('p-preco').value);
  if (!nome || isNaN(preco)) { showToast('warning', 'Preencha nome e preço'); return; }

  const dados = {
    nome,
    preco,
    quantidade_estoque: parseInt(document.getElementById('p-estoque').value) || 0,
    categoria: document.getElementById('p-categoria').value.trim() || null,
    descricao: document.getElementById('p-descricao').value.trim() || null
  };

  document.getElementById('save-spinner').classList.remove('d-none');
  document.getElementById('save-btn-text').textContent = 'Salvando...';

  const res = id
    ? await apiFetch(`/api/products/${id}`, { method: 'PUT', body: JSON.stringify(dados) })
    : await apiFetch('/api/products/', { method: 'POST', body: JSON.stringify(dados) });

  document.getElementById('save-spinner').classList.add('d-none');
  document.getElementById('save-btn-text').textContent = 'Salvar';

  if (res && res.ok) {
    _productModal().hide();
    showToast('success', id ? 'Produto atualizado!' : 'Produto criado!');
    loadProducts();
  } else if (res) {
    const err = await res.json();
    showToast('danger', err.erro || 'Erro ao salvar');
  }
}

function askDeleteProduct(id, nome) {
  _deleteProductId = id;
  document.getElementById('delete-name').textContent = nome;
  bootstrap.Modal.getOrCreateInstance(document.getElementById('delete-modal')).show();
}

async function confirmDeleteProduct() {
  if (!_deleteProductId) return;
  const res = await apiFetch(`/api/products/${_deleteProductId}`, { method: 'DELETE' });
  bootstrap.Modal.getInstance(document.getElementById('delete-modal')).hide();
  if (res && res.ok) {
    showToast('success', 'Produto excluído!');
    loadProducts();
  } else {
    showToast('danger', 'Erro ao excluir');
  }
  _deleteProductId = null;
}

/* ═══════════════════════════════════════════════════════════
   CUSTOMERS
═══════════════════════════════════════════════════════════ */
let _customers = [];
let _deleteCustomerId = null;

async function loadCustomers() {
  const res = await apiFetch('/api/customers/');
  if (!res) return;
  _customers = await res.json();
  renderCustomers(_customers);
}

function renderCustomers(list) {
  const tbody = document.getElementById('customers-body');
  if (!tbody) return;
  if (list.length === 0) {
    tbody.innerHTML = '<tr><td colspan="5" class="text-center text-muted py-4">Nenhum cliente cadastrado</td></tr>';
    return;
  }
  tbody.innerHTML = list.map(c => `
    <tr>
      <td>${c.id}</td>
      <td><strong>${c.nome}</strong></td>
      <td>${c.telefone || '<span class="text-muted">—</span>'}</td>
      <td>${c.email || '<span class="text-muted">—</span>'}</td>
      <td class="text-end">
        <button class="btn btn-sm btn-outline-primary me-1" onclick="editCustomer(${c.id})">
          <i class="bi bi-pencil"></i>
        </button>
        <button class="btn btn-sm btn-outline-danger" onclick="askDeleteCustomer(${c.id}, '${c.nome.replace(/'/g, "\\'")}')">
          <i class="bi bi-trash3"></i>
        </button>
      </td>
    </tr>
  `).join('');
}

const _customerModal = () => bootstrap.Modal.getOrCreateInstance(document.getElementById('customer-modal'));

function openCustomerModal() {
  document.getElementById('modal-title').textContent = 'Novo Cliente';
  document.getElementById('customer-id').value = '';
  ['c-nome', 'c-telefone', 'c-email'].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.value = '';
  });
  _customerModal().show();
}

function editCustomer(id) {
  const c = _customers.find(x => x.id === id);
  if (!c) return;
  document.getElementById('modal-title').textContent = 'Editar Cliente';
  document.getElementById('customer-id').value = c.id;
  document.getElementById('c-nome').value = c.nome;
  document.getElementById('c-telefone').value = c.telefone || '';
  document.getElementById('c-email').value = c.email || '';
  _customerModal().show();
}

async function saveCustomer() {
  const id = document.getElementById('customer-id').value;
  const nome = document.getElementById('c-nome').value.trim();
  if (!nome) { showToast('warning', 'Nome é obrigatório'); return; }

  const dados = {
    nome,
    telefone: document.getElementById('c-telefone').value.trim() || null,
    email: document.getElementById('c-email').value.trim() || null
  };

  document.getElementById('save-spinner').classList.remove('d-none');
  document.getElementById('save-btn-text').textContent = 'Salvando...';

  const res = id
    ? await apiFetch(`/api/customers/${id}`, { method: 'PUT', body: JSON.stringify(dados) })
    : await apiFetch('/api/customers/', { method: 'POST', body: JSON.stringify(dados) });

  document.getElementById('save-spinner').classList.add('d-none');
  document.getElementById('save-btn-text').textContent = 'Salvar';

  if (res && res.ok) {
    _customerModal().hide();
    showToast('success', id ? 'Cliente atualizado!' : 'Cliente criado!');
    loadCustomers();
  } else if (res) {
    const err = await res.json();
    showToast('danger', err.erro || 'Erro ao salvar');
  }
}

function askDeleteCustomer(id, nome) {
  _deleteCustomerId = id;
  document.getElementById('delete-name').textContent = nome;
  bootstrap.Modal.getOrCreateInstance(document.getElementById('delete-modal')).show();
}

async function confirmDeleteCustomer() {
  if (!_deleteCustomerId) return;
  const res = await apiFetch(`/api/customers/${_deleteCustomerId}`, { method: 'DELETE' });
  bootstrap.Modal.getInstance(document.getElementById('delete-modal')).hide();
  if (res && res.ok) {
    showToast('success', 'Cliente excluído!');
    loadCustomers();
  } else {
    showToast('danger', 'Erro ao excluir');
  }
  _deleteCustomerId = null;
}

/* ═══════════════════════════════════════════════════════════
   SALES
═══════════════════════════════════════════════════════════ */
let _salesProducts = [];
let _salesCustomers = [];

async function loadSales() {
  const [salesRes, prodsRes, custsRes] = await Promise.all([
    apiFetch('/api/sales/'),
    apiFetch('/api/products/'),
    apiFetch('/api/customers/')
  ]);
  if (!salesRes || !prodsRes || !custsRes) return;

  const sales = await salesRes.json();
  _salesProducts = await prodsRes.json();
  _salesCustomers = await custsRes.json();

  const tbody = document.getElementById('sales-body');
  if (!tbody) return;

  if (sales.length === 0) {
    tbody.innerHTML = '<tr><td colspan="5" class="text-center text-muted py-4">Nenhuma venda registrada</td></tr>';
    return;
  }

  tbody.innerHTML = sales.slice().reverse().map(v => {
    const cliente = _salesCustomers.find(c => c.id === v.customer_id);
    return `
      <tr style="cursor:pointer" onclick="showSaleDetail(${v.id})">
        <td>#${v.id}</td>
        <td>${formatDate(v.data_venda)}</td>
        <td>${cliente ? cliente.nome : '<span class="text-muted">—</span>'}</td>
        <td>${v.itens.length} ${v.itens.length === 1 ? 'item' : 'itens'}</td>
        <td class="text-end"><strong>${formatMoney(v.valor_total)}</strong></td>
      </tr>
    `;
  }).join('');

  _allSales = sales;
}

let _allSales = [];

function showSaleDetail(id) {
  const venda = _allSales.find(v => v.id === id);
  if (!venda) return;
  const cliente = _salesCustomers.find(c => c.id === venda.customer_id);
  const itens = venda.itens.map(i => {
    const prod = _salesProducts.find(p => p.id === i.product_id);
    return `
      <tr>
        <td>${prod ? prod.nome : `Produto #${i.product_id}`}</td>
        <td class="text-center">${i.quantidade}</td>
        <td class="text-end">${formatMoney(i.preco_unitario)}</td>
        <td class="text-end">${formatMoney(i.preco_unitario * i.quantidade)}</td>
      </tr>
    `;
  }).join('');

  document.getElementById('detail-body').innerHTML = `
    <p><strong>Data:</strong> ${formatDate(venda.data_venda)}</p>
    <p><strong>Cliente:</strong> ${cliente ? cliente.nome : '—'}</p>
    <table class="table table-sm mt-3">
      <thead>
        <tr>
          <th>Produto</th><th class="text-center">Qtd</th>
          <th class="text-end">Unitário</th><th class="text-end">Subtotal</th>
        </tr>
      </thead>
      <tbody>${itens}</tbody>
      <tfoot>
        <tr>
          <td colspan="3" class="text-end"><strong>Total</strong></td>
          <td class="text-end"><strong class="text-success">${formatMoney(venda.valor_total)}</strong></td>
        </tr>
      </tfoot>
    </table>
  `;
  bootstrap.Modal.getOrCreateInstance(document.getElementById('detail-modal')).show();
}

function openSaleModal() {
  document.getElementById('sale-items').innerHTML = '';
  const sel = document.getElementById('s-customer');
  sel.innerHTML = '<option value="">— Sem cliente —</option>';
  _salesCustomers.forEach(c => {
    sel.insertAdjacentHTML('beforeend', `<option value="${c.id}">${c.nome}</option>`);
  });
  updateSaleTotal();
  addSaleItem();
  bootstrap.Modal.getOrCreateInstance(document.getElementById('sale-modal')).show();
}

function addSaleItem() {
  const container = document.getElementById('sale-items');
  const options = _salesProducts.map(p =>
    `<option value="${p.id}" data-preco="${p.preco}">${p.nome} — ${formatMoney(p.preco)}</option>`
  ).join('');
  const idx = Date.now();
  container.insertAdjacentHTML('beforeend', `
    <div class="sale-item-row" id="srow-${idx}">
      <select class="form-select form-select-sm" id="sp-${idx}" onchange="updateSaleTotal()">
        <option value="">Selecionar produto...</option>
        ${options}
      </select>
      <input type="number" class="form-control form-control-sm" id="sq-${idx}"
             value="1" min="1" oninput="updateSaleTotal()" style="max-width:80px">
      <button class="btn btn-sm btn-outline-danger" onclick="document.getElementById('srow-${idx}').remove(); updateSaleTotal()">
        <i class="bi bi-x"></i>
      </button>
    </div>
  `);
}

function updateSaleTotal() {
  let total = 0;
  document.querySelectorAll('.sale-item-row').forEach(row => {
    const sel = row.querySelector('select');
    const qty = row.querySelector('input');
    if (sel && sel.value && qty) {
      const opt = sel.querySelector(`option[value="${sel.value}"]`);
      if (opt) total += parseFloat(opt.dataset.preco) * parseInt(qty.value || 0);
    }
  });
  document.getElementById('sale-total').textContent = formatMoney(total);
}

async function saveSale() {
  const customer_id = document.getElementById('s-customer').value || null;
  const itens = [];
  let valid = true;

  document.querySelectorAll('.sale-item-row').forEach(row => {
    const sel = row.querySelector('select');
    const qty = row.querySelector('input');
    if (sel && sel.value && qty) {
      itens.push({ product_id: parseInt(sel.value), quantidade: parseInt(qty.value) });
    } else if (sel && !sel.value) {
      valid = false;
    }
  });

  if (!valid || itens.length === 0) {
    showToast('warning', 'Selecione ao menos um produto em todos os itens');
    return;
  }

  document.getElementById('sale-spinner').classList.remove('d-none');
  document.getElementById('sale-btn-text').textContent = 'Registrando...';

  const res = await apiFetch('/api/sales/', {
    method: 'POST',
    body: JSON.stringify({ customer_id: customer_id ? parseInt(customer_id) : null, itens })
  });

  document.getElementById('sale-spinner').classList.add('d-none');
  document.getElementById('sale-btn-text').textContent = 'Registrar Venda';

  if (res && res.ok) {
    bootstrap.Modal.getInstance(document.getElementById('sale-modal')).hide();
    showToast('success', 'Venda registrada com sucesso!');
    loadSales();
  } else if (res) {
    const err = await res.json();
    showToast('danger', err.erro || 'Erro ao registrar venda');
  }
}
