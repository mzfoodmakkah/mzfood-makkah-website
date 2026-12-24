import { WHATSAPP_NUMBER, whatsappUrl, meccaDateTime } from './order-message.js';

const DELIVERY_SAR = 20;
const CART_KEY = 'mz-food-order:cart:v1';
const SESSION_KEY = 'mz-food-order:whatsapp:v1';
const MAX_PER_DISH = 99;
const MAX_PORTIONS = 300;
const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
const cartDialog = $('#cart-dialog');
const privacyDialog = $('#privacy-dialog');
const form = $('#checkout-form');
const moneyNumber = new Intl.NumberFormat('ru-RU', { maximumFractionDigits: 0 });
const fields = ['name', 'address', 'comment'];
let storageWarningShown = false;
let toastTimer;

function readStorage(storage, key, fallback) {
  try { return JSON.parse(storage.getItem(key)) ?? fallback; } catch { return fallback; }
}
function writeStorage(storage, key, value) {
  try { storage.setItem(key, JSON.stringify(value)); }
  catch {
    if (!storageWarningShown) {
      storageWarningShown = true;
      toast('Браузер не разрешил сохранить данные. Не закрывайте эту вкладку до оформления.');
    }
  }
}
function getStorage(name) {
  try { return window[name]; } catch { return { getItem() { return null; }, setItem() { throw new Error('Storage unavailable'); } }; }
}
const persistentStorage = getStorage('localStorage');
const tabStorage = getStorage('sessionStorage');
const savedSession = readStorage(tabStorage, SESSION_KEY, {});
const state = {
  menu: [], cart: {},
  category: 'Все блюда', search: '', selectedVariants: {}, stage: 'cart',
  customer: savedSession.customer && typeof savedSession.customer === 'object' ? savedSession.customer : {},
  success: validSuccess(savedSession.success) ? savedSession.success : null,
};

function validWhatsappUrl(value) {
  try {
    const url = new URL(value);
    return url.origin === 'https://wa.me' && url.pathname === '/' + WHATSAPP_NUMBER
      && !url.username && !url.password && url.searchParams.has('text');
  } catch { return false; }
}
function validSuccess(value) {
  return value && typeof value === 'object' && validWhatsappUrl(value.whatsappUrl) && Number.isFinite(value.totalSar) && value.totalSar >= 0;
}
function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
}
function rialWord(amount) {
  const number = Math.abs(Math.round(amount));
  const last = number % 10, hundred = number % 100;
  return last === 1 && hundred !== 11 ? 'риял' : last >= 2 && last <= 4 && (hundred < 12 || hundred > 14) ? 'рияла' : 'риялов';
}
function price(sar) { return `${moneyNumber.format(sar)} ${rialWord(sar)}`; }
function deliveryPrice() { return price(DELIVERY_SAR); }
function portionWord(count) {
  const last = count % 10, hundred = count % 100;
  return last === 1 && hundred !== 11 ? 'порция' : last >= 2 && last <= 4 && (hundred < 12 || hundred > 14) ? 'порции' : 'порций';
}
function cartEntries() { return state.menu.filter(dish => state.cart[dish.id] > 0).map(dish => ({ ...dish, quantity: state.cart[dish.id] })); }
function countPortions() { return Object.values(state.cart).reduce((sum, count) => sum + count, 0); }
function subtotal() { return cartEntries().reduce((sum, dish) => sum + dish.price * dish.quantity, 0); }
function total() { return subtotal() + (countPortions() ? DELIVERY_SAR : 0); }
function saveSession() {
  writeStorage(tabStorage, SESSION_KEY, { customer: state.customer, success: state.success });
}
function saveCart() { writeStorage(persistentStorage, CART_KEY, state.cart); }
function toast(message) {
  const element = $('#toast');
  element.textContent = message;
  element.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { element.hidden = true; }, 4200);
}
function updateDialogLock() { document.body.classList.toggle('dialog-open', cartDialog.open || privacyDialog.open); }
function showStage(stage, focus = true) {
  state.stage = state.success ? 'success' : stage;
  if (state.stage === 'contact' && !countPortions()) state.stage = 'cart';
  $('#cart-panel').hidden = state.stage !== 'cart';
  $('#contact-panel').hidden = state.stage !== 'contact';
  $('#success-panel').hidden = state.stage !== 'success';
  $('#checkout-progress').hidden = state.stage === 'success';
  $('#cart-title').textContent = state.stage === 'contact' ? 'Куда привезти?' : state.stage === 'success' ? 'Почти готово' : 'Корзина';
  $('#dialog-kicker').textContent = state.stage === 'success' ? 'MZ Food' : 'Ваш заказ';
  $$('[data-stage]').forEach(element => {
    if (element.dataset.stage === state.stage) element.setAttribute('aria-current', 'step');
    else element.removeAttribute('aria-current');
  });
  if (focus && cartDialog.open) {
    cartDialog.scrollTop = 0;
    $('#cart-title').focus({ preventScroll: true });
  }
}
function openCart() {
  renderCart();
  if (!cartDialog.open) cartDialog.showModal();
  updateDialogLock();
  showStage(state.success ? 'success' : state.stage);
}

function renderCategories() {
  const categories = ['Все блюда', ...new Set(state.menu.map(dish => dish.category))];
  $('#categories').innerHTML = categories.map(category => `<button type="button" data-category="${escapeHtml(category)}" aria-pressed="${state.category === category}">${escapeHtml(category)}</button>`).join('');
}
function dishQuantity(dish) {
  const quantity = state.cart[dish.id] || 0;
  return `<div class="dish-controls"><button type="button" class="add-button" data-change="1" data-dish="${escapeHtml(dish.id)}" aria-label="Добавить ${escapeHtml(dish.name)} в корзину" ${quantity ? 'hidden' : ''}><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M10 3v14M3 10h14"/></svg>В корзину</button><div class="quantity" ${quantity ? '' : 'hidden'}><button type="button" data-change="-1" data-dish="${escapeHtml(dish.id)}" aria-label="Убрать одну порцию: ${escapeHtml(dish.name)}">−</button><output aria-label="Количество порций ${escapeHtml(dish.name)}">${quantity}</output><button type="button" data-change="1" data-dish="${escapeHtml(dish.id)}" aria-label="Добавить одну порцию: ${escapeHtml(dish.name)}">+</button></div></div>`;
}
function dishImages(dish) {
  const base = dish.image.slice(0, -'.webp'.length);
  return {
    small: `${base}-360.webp`,
    medium: `${base}-640.webp`,
    large: dish.image,
  };
}
function renderDishCard(dish) {
  const variants = dish.group ? state.menu.filter(item => item.group === dish.group) : [];
  const selected = variants.find(item => item.id === state.selectedVariants[dish.group]) || dish;
  const images = dishImages(selected);
  const choices = variants.length > 1 ? `<div class="variant-options" role="group" aria-label="Выбор варианта: ${escapeHtml(dish.displayName || dish.name)}">${variants.map(item => `<button type="button" data-variant="${escapeHtml(item.id)}" aria-pressed="${item.id === selected.id}">${escapeHtml(item.variantLabel)}</button>`).join('')}</div>` : '';
  return `<article class="dish" data-card="${escapeHtml(selected.id)}"><img class="dish-image" src="${escapeHtml(images.medium)}" srcset="${escapeHtml(images.small)} 360w, ${escapeHtml(images.medium)} 640w, ${escapeHtml(images.large)} 1000w" sizes="(max-width:370px) calc((100vw - 40px)/2), (max-width:600px) calc((100vw - 48px)/2), (max-width:800px) calc((100vw - 78px)/2), (max-width:1100px) calc((100vw - 100px)/3), (max-width:1280px) calc((100vw - 136px)/3), 382px" width="640" height="480" alt="${escapeHtml(selected.displayName || selected.name)} MZ Food" decoding="async"><div class="dish-title-row"><h3>${escapeHtml(selected.displayName || selected.name)}</h3><span class="dish-price" data-price="${selected.price}">${price(selected.price)}</span></div><p class="dish-info">${escapeHtml(variants.length > 1 ? 'Выберите подачу' : selected.portion || selected.description || 'Домашняя кухня MZ Food')}</p>${choices}${dishQuantity(selected)}</article>`;
}
function renderMenu() {
  const query = state.search.trim().toLocaleLowerCase('ru');
  const visible = state.menu.filter(dish => (state.category === 'Все блюда' || dish.category === state.category)
    && `${dish.name} ${dish.displayName || ''} ${dish.variantLabel || ''} ${dish.description} ${dish.category}`.toLocaleLowerCase('ru').includes(query));
  const shownGroups = new Set();
  $('#menu-grid').innerHTML = visible.filter(dish => {
    if (!dish.group) return true;
    if (shownGroups.has(dish.group)) return false;
    shownGroups.add(dish.group);
    return true;
  }).map(renderDishCard).join('');
  const status = $('#catalog-status');
  status.hidden = visible.length > 0;
  status.textContent = visible.length ? '' : 'Такого блюда не нашли. Попробуйте другое название или категорию.';
}
function updateMenuQuantities() {
  $$('.dish[data-card]').forEach(card => {
    const quantity = state.cart[card.dataset.card] || 0;
    const addButton = $('.add-button', card);
    const counter = $('.quantity', card);
    const previousFocus = card.contains(document.activeElement) ? document.activeElement : null;
    addButton.hidden = quantity > 0;
    counter.hidden = quantity === 0;
    $('output', counter).textContent = quantity;
    if (previousFocus?.closest('.quantity') && !quantity) addButton.focus({ preventScroll: true });
    else if (previousFocus === addButton && quantity) $('[data-change="1"]', counter).focus({ preventScroll: true });
  });
}
function renderPrices() {
  $$('[data-price]').forEach(element => { element.textContent = price(Number(element.dataset.price)); });
  $$('[data-delivery-price]').forEach(element => { element.textContent = deliveryPrice(); });
}
function renderCart() {
  const entries = cartEntries();
  const count = countPortions();
  $$('[data-cart-count]').forEach(element => { element.textContent = state.success ? '✓' : count; });
  $$('[data-cart-label]').forEach(element => { element.textContent = state.success ? 'Ваш заказ' : 'Корзина'; });
  $('[data-mobile-cart-label]').textContent = state.success ? 'Ваш заказ' : 'Корзина';
  $('#mobile-cart').hidden = count === 0 && !state.success;
  $('#mobile-cart-total').textContent = state.success ? price(state.success.totalSar) : price(total());
  document.body.classList.toggle('has-cart', count > 0 || !!state.success);
  $('#cart-empty').hidden = count > 0;
  $('#cart-content').hidden = count === 0;
  $('#cart-items').innerHTML = entries.map(dish => `<article class="cart-item" data-cart-item="${escapeHtml(dish.id)}"><img src="${escapeHtml(dishImages(dish).small)}" alt="" width="84" height="63"><div><h3>${escapeHtml(dish.name)}</h3><p class="cart-item-unit">${price(dish.price)} за порцию</p><div class="quantity"><button type="button" data-change="-1" data-dish="${escapeHtml(dish.id)}" aria-label="Убрать одну порцию: ${escapeHtml(dish.name)}">−</button><output aria-label="Количество порций ${escapeHtml(dish.name)}">${dish.quantity}</output><button type="button" data-change="1" data-dish="${escapeHtml(dish.id)}" aria-label="Добавить одну порцию: ${escapeHtml(dish.name)}">+</button></div></div><span class="cart-line-total">${price(dish.price * dish.quantity)}</span></article>`).join('');
  $$('[data-subtotal]').forEach(element => { element.textContent = price(subtotal()); });
  $$('[data-delivery-total]').forEach(element => { element.textContent = price(DELIVERY_SAR); });
  $$('[data-total]').forEach(element => { element.textContent = price(total()); });
  $('#checkout-count').textContent = `${count} ${portionWord(count)}`;
  if (state.success) renderSuccess();
}
function renderSuccess() {
  if (!state.success) return;
  $('#saved-total').textContent = price(state.success.totalSar);
  $('#whatsapp-recovery').href = state.success.whatsappUrl;
}
function changeQuantity(id, change, origin) {
  if (state.success) { openCart(); return; }
  const dish = state.menu.find(item => item.id === id);
  if (!dish) return;
  const current = state.cart[id] || 0;
  if (change > 0 && (current >= MAX_PER_DISH || countPortions() >= MAX_PORTIONS)) {
    toast(current >= MAX_PER_DISH ? 'В одной заявке можно заказать до 99 порций одного блюда.' : 'В одной заявке можно заказать до 300 порций.');
    return;
  }
  const next = Math.max(0, current + change);
  if (next) state.cart[id] = next; else delete state.cart[id];
  saveCart(); saveSession();
  updateMenuQuantities();
  const wasInCart = origin?.closest('#cart-items');
  renderCart();
  if (wasInCart && cartDialog.open) {
    const item = $$('[data-cart-item]').find(element => element.dataset.cartItem === id);
    const nextFocus = item ? $(`[data-change="${change}"]`, item) : $('[data-change]', $('#cart-items')) || $('[data-close-cart]', $('#cart-panel'));
    nextFocus?.focus({ preventScroll: true });
  }
  if (change > 0 && current === 0 && !wasInCart) toast(`${dish.name} — в корзине`);
}
function customerFromForm() {
  return Object.fromEntries(fields.map(key => [key, $(`#customer-${key}`).value]));
}
function clearFieldError(key) {
  $(`#${key}-error`).hidden = true;
  $(`#customer-${key}`).removeAttribute('aria-invalid');
}
function validateCustomer() {
  const values = customerFromForm();
  const errors = {};
  if (values.name.trim().length < 2 || values.name.trim().length > 80) errors.name = 'Укажите имя: от 2 до 80 символов.';
  if (values.address.trim().length < 5 || values.address.trim().length > 250) errors.address = 'Укажите название отеля или адрес: от 5 до 250 символов.';
  if (values.comment.length > 500) errors.comment = 'Сократите пожелания до 500 символов.';
  fields.forEach(key => {
    clearFieldError(key);
    if (errors[key]) {
      const error = $(`#${key}-error`);
      error.textContent = errors[key]; error.hidden = false;
      $(`#customer-${key}`).setAttribute('aria-invalid', 'true');
    }
  });
  if (Object.keys(errors).length) {
    $(`#customer-${Object.keys(errors)[0]}`).focus();
    return null;
  }
  return { name: values.name.trim(), address: values.address.trim(), comment: values.comment.trim() };
}
// The browser prepares the message. The guest sends it in WhatsApp.
function submitOrder(event) {
  event.preventDefault();
  if (state.success) return;
  if (!countPortions()) { showStage('cart'); return; }
  const customer = validateCustomer();
  if (!customer) return;
  const entries = cartEntries().sort((a, b) => a.id.localeCompare(b.id, 'en'));
  const items = entries.map(dish => ({ name: dish.name, quantity: dish.quantity, lineTotalSAR: dish.price * dish.quantity }));
  const subtotalSAR = items.reduce((sum, item) => sum + item.lineTotalSAR, 0);
  const link = whatsappUrl({ meccaDateTime: meccaDateTime(new Date()), customer, items, subtotalSAR, deliverySAR: DELIVERY_SAR, totalSAR: subtotalSAR + DELIVERY_SAR });
  state.customer = customerFromForm();
  state.success = { whatsappUrl: link, totalSar: subtotalSAR + DELIVERY_SAR, createdAt: new Date().toISOString() };
  saveSession();
  renderCart(); showStage('success');
  // Still inside the guest's tap, so the phone hands the link straight to the WhatsApp app.
  window.location.assign(link);
}
async function loadMenu() {
  $('#retry-menu').disabled = true;
  $('#menu-error').hidden = true;
  $('#catalog-status').hidden = false;
  $('#catalog-status').textContent = 'Загружаем меню…';
  try {
    const response = await fetch('menu.json', { cache: 'no-cache' });
    if (!response.ok) throw new Error('Menu unavailable');
    const menu = await response.json();
    if (!Array.isArray(menu) || !menu.length || menu.some(dish => !/^[a-z0-9-]+$/.test(dish.id) || typeof dish.name !== 'string' || typeof dish.category !== 'string' || !Number.isFinite(dish.price) || dish.price <= 0 || !/^assets\/styled\/[a-z0-9-]+\.webp$/.test(dish.image))) throw new Error('Invalid menu');
    state.menu = menu;
    const savedCart = readStorage(persistentStorage, CART_KEY, {});
    let count = 0;
    state.cart = {};
    for (const dish of menu) {
      const value = Math.min(MAX_PER_DISH, MAX_PORTIONS - count, Math.max(0, Math.trunc(Number(savedCart?.[dish.id])) || 0));
      if (value) { state.cart[dish.id] = value; count += value; }
    }
    saveCart(); renderCategories(); renderMenu(); renderPrices(); renderCart();
    if (state.success) openCart();
  } catch {
    $('#menu-error').hidden = false;
    $('#catalog-status').hidden = true;
    if (state.success) { renderCart(); openCart(); }
  } finally { $('#retry-menu').disabled = false; }
}

document.addEventListener('click', event => {
  const variantButton = event.target.closest('button[data-variant]');
  if (variantButton) {
    const variant = state.menu.find(item => item.id === variantButton.dataset.variant);
    if (variant?.group) {
      state.selectedVariants[variant.group] = variant.id;
      renderMenu();
      $(`[data-variant="${variant.id}"]`)?.focus({ preventScroll: true });
    }
  }
  const quantityButton = event.target.closest('button[data-change]');
  if (quantityButton) changeQuantity(quantityButton.dataset.dish, Number(quantityButton.dataset.change), quantityButton);
  const openButton = event.target.closest('[data-open-cart]');
  if (openButton) openCart();
  if (event.target.closest('[data-close-cart]')) cartDialog.close();
  if (event.target.closest('[data-open-privacy]')) { privacyDialog.showModal(); updateDialogLock(); }
  const categoryButton = event.target.closest('[data-category]');
  if (categoryButton) {
    state.category = categoryButton.dataset.category;
    $$('[data-category]').forEach(button => button.setAttribute('aria-pressed', String(button === categoryButton)));
    renderMenu();
  }
});
$('#menu-search').addEventListener('input', event => { state.search = event.target.value; renderMenu(); });
$('#to-checkout').addEventListener('click', () => { renderCart(); showStage('contact'); });
$('#back-to-cart').addEventListener('click', () => showStage('cart'));
$('#retry-menu').addEventListener('click', loadMenu);
$('#close-privacy').addEventListener('click', () => privacyDialog.close());
cartDialog.addEventListener('close', updateDialogLock);
privacyDialog.addEventListener('close', updateDialogLock);
form.addEventListener('submit', submitOrder);
fields.forEach(key => {
  const element = $(`#customer-${key}`);
  element.value = typeof state.customer[key] === 'string' ? state.customer[key].slice(0, element.maxLength) : '';
  element.addEventListener('input', () => {
    clearFieldError(key);
    state.customer = customerFromForm(); saveSession();
  });
});
$('#new-order').addEventListener('click', () => {
  state.success = null; state.cart = {}; state.stage = 'cart';
  saveCart(); saveSession();
  renderCart(); updateMenuQuantities(); showStage('cart', false); cartDialog.close();
  $('#menu').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  toast('Можно собрать новый заказ.');
});
renderPrices();
loadMenu();
