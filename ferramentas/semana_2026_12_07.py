"""Artes estaticas da semana 07 a 13/12/2026. Uso: python3 semana_2026_12_07.py <dir_artes>"""
import sys
from artes import render, ACCENT, RED, GREEN, WHITE

OUT = sys.argv[1] if len(sys.argv) > 1 else "artes"

POSTS = {
    # SEGUNDA - carrossel educar (checklist salvavel)
    "2026-12-07-carrossel-checklist-site": [
        dict(t="hook", kicker="CHECKLIST", lines=[("7 coisas que todo", WHITE), ("site de negócio", WHITE), ("precisa ter", ACCENT)], size=88,
             sub="Salve e confira no seu site hoje."),
        dict(t="item", num="01", title="Uma frase que diz o que você faz",
             body="Logo no topo, sem rodeio. Quem chega precisa entender em poucos segundos se está no lugar certo.",
             tip="Teste: leia em voz alta. Parece conversa com cliente?"),
        dict(t="item", num="02", title="Botão de contato sempre à vista",
             body="WhatsApp, telefone ou formulário. Se a pessoa precisa procurar como falar com você, ela desiste."),
        dict(t="item", num="03", title="Funcionar bem no celular",
             body="Grande parte das visitas vem do celular. Textos legíveis, botões fáceis de tocar e nada cortado na tela."),
        dict(t="item", num="04", title="Carregar rápido",
             body="Imagens leves e hospedagem adequada. Página que demora para abrir perde a atenção antes de mostrar qualquer coisa."),
        dict(t="item", num="05", title="Seus serviços explicados com clareza",
             body="O que você oferece, para quem e como funciona. Menos “soluções inovadoras”, mais exemplos concretos."),
        dict(t="item", num="06", title="Provas de que você existe de verdade",
             body="Fotos reais do trabalho, endereço ou região de atendimento, CNPJ e trabalhos entregues. Confiança vem de detalhes."),
        dict(t="item", num="07", title="Ser encontrado no Google",
             body="Títulos e descrições bem escritos em cada página e um perfil no Google Empresas ligado ao site.",
             tip="Termo técnico: isso se chama SEO, otimização para buscadores."),
        dict(t="cta", lines=[("Quantos itens", WHITE), ("o seu site tem?", ACCENT)],
             body="Conta nos comentários de 0 a 7. Se faltar algum, a gente te ajuda a resolver.",
             buttons=[("Salve para consultar depois", ACCENT), ("Fale com a gente no direct", GREEN)]),
    ],
    # QUARTA - imagem unica autoridade (processo)
    "2026-12-09-imagem-como-nasce-um-site": [
        dict(t="steps", title="Como nasce um site aqui na MA",
             sub="O caminho do primeiro papo até o site no ar.",
             steps=[("Conversa", "Entender o negócio, o cliente e o objetivo"),
                    ("Estrutura", "Definir páginas, textos e o caminho até o contato"),
                    ("Design", "Visual com a identidade da sua marca"),
                    ("Desenvolvimento", "Código rápido, seguro e pronto para celular"),
                    ("Entrega e ajustes", "Publicação, testes e acompanhamento")],
             foot="Quer começar pela etapa 1? Chama no direct."),
    ],
    # QUINTA - carrossel mito x verdade
    "2026-12-10-carrossel-mitos-site": [
        dict(t="hook", kicker="MITO x VERDADE", lines=[("5 mitos que", WHITE), ("travam o site", WHITE), ("do seu negócio", ACCENT)],
             sub="Qual deles você já ouviu?"),
        dict(t="mito", mito="“Meu Instagram já basta, não preciso de site.”",
             verdade="O Instagram mostra seu trabalho. O site organiza tudo num lugar seu, aparece no Google e não depende do algoritmo."),
        dict(t="mito", mito="“Site é só para empresa grande.”",
             verdade="Uma página simples e bem feita já ajuda um autônomo a ser encontrado e passar confiança."),
        dict(t="mito", mito="“Depois que fica pronto, não precisa mexer.”",
             verdade="Serviços, preços e fotos mudam. Um site atualizado mostra que o negócio está ativo."),
        dict(t="mito", mito="“Quanto mais efeitos, mais profissional.”",
             verdade="Animação demais deixa lento e distrai. Profissional é ser claro, rápido e fácil de usar."),
        dict(t="mito", mito="“Com IA qualquer um faz igual.”",
             verdade="A IA acelera muito o trabalho. Mas estratégia, identidade e o caminho até a venda ainda pedem decisão humana."),
        dict(t="cta", lines=[("Qual mito você", WHITE), ("já ouviu por aí?", ACCENT)],
             body="Comenta o número (1 a 5). E se quiser tirar o site do papel, é só chamar.",
             buttons=[("Fale com a gente no direct", ACCENT), ("Salve e mande para um amigo", GREEN)]),
    ],
    # SABADO - imagem unica engajamento (enquete nos comentarios)
    "2026-12-12-imagem-enquete-gargalo": [
        dict(t="poll", kicker="ENQUETE", title="Onde seu negócio mais perde tempo hoje?",
             options=[("A", "Respondendo mensagens"), ("B", "Organizando agenda"),
                      ("C", "Controlando planilhas"), ("D", "Fazendo orçamentos")],
             foot="Responde com a letra nos comentários"),
    ],
    # DOMINGO - carrossel oferta
    "2026-12-13-carrossel-oferta-2027": [
        dict(t="hook", kicker="PLANEJE 2027", lines=[("Comece 2027", WHITE), ("com o site", WHITE), ("já pronto", ACCENT)],
             sub="Use dezembro para resolver o que ficou para depois o ano todo."),
        dict(t="item", num="01", title="Por que agora",
             body="Janeiro é quando muita gente pesquisa, planeja e contrata. Quem já está com o site no ar sai na frente."),
        dict(t="item", num="02", title="O que a gente faz",
             body="Sites institucionais, landing pages, sistemas web, apps e automações sob medida para o seu negócio."),
        dict(t="item", num="03", title="Como funciona",
             body="Uma conversa para entender o objetivo, uma proposta clara com prazo e acompanhamento até a entrega."),
        dict(t="item", num="04", title="O que você recebe",
             body="Site responsivo, rápido, com botão de contato, pronto para o Google e com a cara da sua marca."),
        dict(t="cta", lines=[("Vamos tirar o", WHITE), ("seu site do papel?", ACCENT)],
             body="Manda “2027” no direct e a gente marca uma conversa sem compromisso.",
             buttons=[("Mande “2027” no direct", ACCENT), ("Link na bio", GREEN)]),
    ],
}

if __name__ == "__main__":
    only = sys.argv[2:]
    for name, slides in POSTS.items():
        if only and not any(o in name for o in only):
            continue
        for f in render(name, slides, OUT):
            print(f)
