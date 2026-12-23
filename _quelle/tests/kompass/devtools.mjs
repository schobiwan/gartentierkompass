// DevTools-Prüfung je Seite (in allen Kompass-Repositories gleich): Konsole (Fehler und Warnungen), Skriptfehler,
// „Probleme“ (Issues, über das CDP-Protokoll „Audits“) und fehlgeschlagene Anfragen im Netzwerk.
// Aufruf: const fertig = await devtools(page) vor page.goto; nach dem Laden liefert await fertig() die Meldungen.
export async function devtools(page) {
  const meldungen = new Set();
  const cdp = await page.context().newCDPSession(page);
  cdp.on('Audits.issueAdded', ({ issue }) => meldungen.add(`Problem (Issues): ${issue.details.elementAccessibilityIssueDetails?.elementAccessibilityIssueReason || issue.code}`));
  await cdp.send('Audits.enable');
  page.on('pageerror', e => meldungen.add(`Skriptfehler: ${e.message}`));
  page.on('console', m => { if (['error', 'warning', 'assert'].includes(m.type())) meldungen.add(`Konsole (${m.type()}): ${m.text().slice(0, 160)}`); });
  page.on('requestfailed', r => { if (r.failure()?.errorText !== 'net::ERR_ABORTED') meldungen.add(`Netzwerk: ${r.failure()?.errorText} ${r.url()}`); });
  page.on('response', r => { if (r.status() >= 400) meldungen.add(`Netzwerk: HTTP ${r.status()} ${r.url()}`); });
  return async () => {
    // alles einmal ins Bild holen, damit auch spät geladene Bilder geprüft werden
    await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { scrollTo({ top: y, behavior: 'instant' }); await new Promise(r => setTimeout(r, 20)); } scrollTo({ top: 0, behavior: 'instant' }); });
    await page.waitForLoadState('networkidle');
    return [...meldungen];
  };
}
