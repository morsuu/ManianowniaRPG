// ManianowniaRPG: platnosci. Cena w miedziakach (10 = zelazna, 100 = zlota, 1000 = szmaragdowa). Najpierw portfel, potem monety w ekwipunku.
const $MA = Java.loadClass('io.github.lightman314.lightmanscurrency.api.money.MoneyAPI')
const $CV = Java.loadClass('io.github.lightman314.lightmanscurrency.api.money.value.builtin.CoinValue')
const MONETY = [['szmaragdowa', 1000], ['złota', 100], ['żelazna', 10], ['miedziana', 1]]
const cenaTxt = n => { let o = []; MONETY.forEach(m => { let k = Math.floor(n / m[1]); n -= k * m[1]; if (k > 0) o.push(k + ' ' + (k == 1 ? m[0] : m[0].replace(/a$/, k <= 4 ? 'e' : 'ych'))) }); return o.join(' i ') }
const kasy = p => [$MA.getApi().GetPlayersMoneyHandler(p), $MA.getApi().GetContainersMoneyHandler(p.inventory, p)]
const zaplac = (p, n) => {
  let k = kasy(p), v = $CV.fromNumber('main', n), r = k[0].extractMoney(v, true)
  if (!r.isEmpty() && !k[1].extractMoney(r, true).isEmpty()) { p.tell(Text.of('Masz za mało monet. Potrzebujesz: ' + cenaTxt(n) + '.').red()); return false }
  let reszta = k[0].extractMoney(v, false)
  if (!reszta.isEmpty()) k[1].extractMoney(reszta, false)
  return true
}
