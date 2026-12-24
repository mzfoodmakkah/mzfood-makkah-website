// The guest sends this message directly to the restaurant via WhatsApp.
export const WHATSAPP_NUMBER = '966550839208';

const amount = value => new Intl.NumberFormat('ru-RU', { maximumFractionDigits: 2 }).format(value);

/** "08.11.2026 19:36:44 (Мекка, UTC+3)" */
export function meccaDateTime(date) {
  const parts = Object.fromEntries(new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Asia/Riyadh', year: 'numeric', month: '2-digit', day: '2-digit',
    hour: '2-digit', minute: '2-digit', second: '2-digit', hourCycle: 'h23',
  }).formatToParts(date).filter(part => part.type !== 'literal').map(part => [part.type, part.value]));
  return `${parts.day}.${parts.month}.${parts.year} ${parts.hour}:${parts.minute}:${parts.second} (Мекка, UTC+3)`;
}

export function orderMessage(order) {
  return [
    'Здравствуйте! Хочу подтвердить заказ MZ Food.',
    `Дата: ${order.meccaDateTime}`,
    '',
    `Имя: ${order.customer.name}`,
    `Адрес: ${order.customer.address}`,
    ...(order.customer.comment ? [`Комментарий: ${order.customer.comment}`] : []),
    '',
    ...order.items.map(item => `${item.name} × ${item.quantity} — ${amount(item.lineTotalSAR)} SAR`),
    '',
    `Блюда: ${amount(order.subtotalSAR)} SAR`,
    `Доставка: ${amount(order.deliverySAR)} SAR`,
    `Итого: ${amount(order.totalSAR)} SAR`,
  ].join('\n');
}

export const whatsappUrl = order => `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(orderMessage(order))}`;
