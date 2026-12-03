from pathlib import Path
p=Path(__file__).resolve().parent
html=(p/'index.template.html').read_text(encoding='utf-8')
css=(p/'styles.css').read_text(encoding='utf-8')
js=(p/'app.js').read_text(encoding='utf-8').replace('</script','<\\/script')
html=html.replace('<link rel="stylesheet" href="styles.css">','<style>\n'+css+'\n</style>').replace('<script src="app.js" defer></script>','<script>\n'+js+'\n</script>')
(p/'index.html').write_text(html,encoding='utf-8')
print('Built standalone index.html')
