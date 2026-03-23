from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

DESTINOS_NACIONAIS = [
    {
        "nome": "Fernando de Noronha",
        "estado": "PE",
        "descricao": "Arquipélago paradisíaco com praias cristalinas e vida marinha exuberante.",
        "hospedagem_valor": "R$ 8.500",
        "voo_valor": "R$ 2.800",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Fernando+de+Noronha&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/rec/2026-07-23/2026-08-08/",
        "passeios": [
            "Mergulho na Baía do Sancho",
            "Trilha do Atalaia",
            "Passeio de barco pela Ilha",
            "Praia do Leão ao pôr do sol",
            "Snorkeling na Baía dos Porcos"
        ]
    },
    {
        "nome": "Gramado",
        "estado": "RS",
        "descricao": "Charme europeu na Serra Gaúcha com fondue, chocolate e paisagens deslumbrantes.",
        "hospedagem_valor": "R$ 4.200",
        "voo_valor": "R$ 1.200",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Gramado&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/poa/2026-07-23/2026-08-08/",
        "passeios": [
            "Mini Mundo",
            "Lago Negro",
            "Snowland - parque de neve",
            "Rua Coberta e chocolaterias",
            "Vinícolas em Bento Gonçalves"
        ]
    },
    {
        "nome": "Chapada dos Veadeiros",
        "estado": "GO",
        "descricao": "Natureza exuberante com cachoeiras, trilhas e céu estrelado no cerrado goiano.",
        "hospedagem_valor": "R$ 3.000",
        "voo_valor": "R$ 1.000",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Chapada+dos+Veadeiros&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/bsb/2026-07-23/2026-08-08/",
        "passeios": [
            "Cachoeira Santa Bárbara",
            "Vale da Lua",
            "Trilha dos Saltos (120m)",
            "Catarata dos Couros",
            "Mirante da Janela"
        ]
    },
    {
        "nome": "Jericoacoara",
        "estado": "CE",
        "descricao": "Vila rústica com dunas, lagoas e o famoso pôr do sol na Duna do Pôr do Sol.",
        "hospedagem_valor": "R$ 4.800",
        "voo_valor": "R$ 1.600",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Jericoacoara&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/for/2026-07-23/2026-08-08/",
        "passeios": [
            "Duna do Pôr do Sol",
            "Lagoa do Paraíso",
            "Pedra Furada",
            "Kitesurf na praia",
            "Passeio de buggy pelas dunas"
        ]
    },
    {
        "nome": "Bonito",
        "estado": "MS",
        "descricao": "Capital do ecoturismo com rios cristalinos, grutas e flutuação em águas transparentes.",
        "hospedagem_valor": "R$ 3.500",
        "voo_valor": "R$ 1.400",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Bonito+Mato+Grosso+do+Sul&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/cgr/2026-07-23/2026-08-08/",
        "passeios": [
            "Flutuação no Rio Sucuri",
            "Gruta do Lago Azul",
            "Boia Cross no Rio Formoso",
            "Buraco das Araras",
            "Cachoeiras do Rio do Peixe"
        ]
    },
    {
        "nome": "Lençóis Maranhenses",
        "estado": "MA",
        "descricao": "Dunas brancas infinitas com lagoas de água doce em cenário surreal e único no mundo.",
        "hospedagem_valor": "R$ 3.800",
        "voo_valor": "R$ 1.500",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Barreirinhas+Maranhao&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/slz/2026-07-23/2026-08-08/",
        "passeios": [
            "Lagoa Azul e Lagoa Bonita",
            "Passeio de lancha pelo Rio Preguiças",
            "Pequenos Lençóis",
            "Atins - vilarejo preservado",
            "Sobrevoo de avião pelas dunas"
        ]
    },
    {
        "nome": "Florianópolis",
        "estado": "SC",
        "descricao": "Ilha da Magia com mais de 40 praias, trilhas e uma vida noturna agitada.",
        "hospedagem_valor": "R$ 3.200",
        "voo_valor": "R$ 900",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Florianopolis&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/fln/2026-07-23/2026-08-08/",
        "passeios": [
            "Praia da Joaquina e sandboard",
            "Trilha da Lagoinha do Leste",
            "Passeio de barco Costa da Lagoa",
            "Centro histórico de Santo Antônio",
            "Projeto Tamar na Barra da Lagoa"
        ]
    },
    {
        "nome": "Salvador",
        "estado": "BA",
        "descricao": "Capital da alegria com Pelourinho, praias tropicais e culinária baiana irresistível.",
        "hospedagem_valor": "R$ 3.000",
        "voo_valor": "R$ 1.100",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Salvador+Bahia&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/ssa/2026-07-23/2026-08-08/",
        "passeios": [
            "Pelourinho e igrejas históricas",
            "Elevador Lacerda e Mercado Modelo",
            "Praia do Forte e Projeto Tamar",
            "Passeio de escuna pela Baía de Todos os Santos",
            "Acarajé no Rio Vermelho"
        ]
    },
    {
        "nome": "Campos do Jordão",
        "estado": "SP",
        "descricao": "A Suíça brasileira com clima frio, fondue, cervejarias e a charmosa Vila Capivari.",
        "hospedagem_valor": "R$ 4.000",
        "voo_valor": "R$ 800",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Campos+do+Jordao&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/sjk/2026-07-23/2026-08-08/",
        "passeios": [
            "Vila Capivari e lojas",
            "Teleférico do Morro do Elefante",
            "Palácio Boa Vista",
            "Cervejaria Baden Baden",
            "Horto Florestal e trilhas"
        ]
    },
    {
        "nome": "Porto de Galinhas",
        "estado": "PE",
        "descricao": "Piscinas naturais com peixes coloridos e praias de águas mornas no litoral pernambucano.",
        "hospedagem_valor": "R$ 4.500",
        "voo_valor": "R$ 1.400",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Porto+de+Galinhas&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/rec/2026-07-23/2026-08-08/",
        "passeios": [
            "Piscinas naturais de jangada",
            "Praia dos Carneiros",
            "Passeio de buggy pelo litoral",
            "Projeto Hippocampus (cavalos-marinhos)",
            "Mergulho na praia de Muro Alto"
        ]
    },
]

DESTINOS_INTERNACIONAIS = [
    {
        "nome": "Lisboa",
        "pais": "Portugal",
        "descricao": "Cidade histórica com azulejos, pastéis de nata e vistas deslumbrantes do Tejo.",
        "hospedagem_valor": "R$ 6.500",
        "voo_valor": "R$ 4.200",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Lisboa&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/lis/2026-07-23/2026-08-08/",
        "passeios": [
            "Torre de Belém e Mosteiro dos Jerónimos",
            "Bairro de Alfama e Castelo de São Jorge",
            "Pastéis de Belém",
            "Bate-volta a Sintra",
            "Travessia de elétrico 28"
        ]
    },
    {
        "nome": "Buenos Aires",
        "pais": "Argentina",
        "descricao": "Capital do tango com arquitetura europeia, carnes excepcionais e vida cultural intensa.",
        "hospedagem_valor": "R$ 3.500",
        "voo_valor": "R$ 1.800",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Buenos+Aires&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/bue/2026-07-23/2026-08-08/",
        "passeios": [
            "La Boca e Caminito",
            "Show de tango em San Telmo",
            "Recoleta e Cemitério da Recoleta",
            "Puerto Madero ao entardecer",
            "Parrilla e empanadas típicas"
        ]
    },
    {
        "nome": "Cancún",
        "pais": "México",
        "descricao": "Praias caribenhas de água turquesa com ruínas maias e cenotes místicos.",
        "hospedagem_valor": "R$ 7.000",
        "voo_valor": "R$ 3.500",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Cancun&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/cun/2026-07-23/2026-08-08/",
        "passeios": [
            "Ruínas de Chichén Itzá",
            "Isla Mujeres de ferry",
            "Cenote Ik Kil",
            "Snorkeling em Puerto Morelos",
            "Xcaret - parque eco-arqueológico"
        ]
    },
    {
        "nome": "Paris",
        "pais": "França",
        "descricao": "Cidade Luz com arte, gastronomia, moda e monumentos icônicos em cada esquina.",
        "hospedagem_valor": "R$ 9.000",
        "voo_valor": "R$ 5.000",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Paris&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/cdg/2026-07-23/2026-08-08/",
        "passeios": [
            "Torre Eiffel e Champ de Mars",
            "Museu do Louvre",
            "Montmartre e Sacré-Cœur",
            "Cruzeiro pelo Rio Sena",
            "Palácio de Versalhes (bate-volta)"
        ]
    },
    {
        "nome": "Roma",
        "pais": "Itália",
        "descricao": "Cidade Eterna com ruínas romanas, Vaticano, gelato e a dolce vita italiana.",
        "hospedagem_valor": "R$ 7.500",
        "voo_valor": "R$ 4.800",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Roma&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/fco/2026-07-23/2026-08-08/",
        "passeios": [
            "Coliseu e Fórum Romano",
            "Vaticano e Capela Sistina",
            "Fontana di Trevi",
            "Panteão e Piazza Navona",
            "Bate-volta a Pompeia"
        ]
    },
    {
        "nome": "Nova York",
        "pais": "EUA",
        "descricao": "A cidade que nunca dorme: Broadway, Central Park, arranha-céus e diversidade cultural.",
        "hospedagem_valor": "R$ 12.000",
        "voo_valor": "R$ 4.500",
        "booking_url": "https://www.booking.com/searchresults.html?ss=New+York&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/nyca/2026-07-23/2026-08-08/",
        "passeios": [
            "Estátua da Liberdade e Ellis Island",
            "Central Park e Metropolitan Museum",
            "Times Square e Broadway",
            "Brooklyn Bridge ao pôr do sol",
            "Top of the Rock - vista panorâmica"
        ]
    },
    {
        "nome": "Santiago",
        "pais": "Chile",
        "descricao": "Metrópole aos pés dos Andes com vinícolas, cultura e estações de esqui no inverno.",
        "hospedagem_valor": "R$ 4.000",
        "voo_valor": "R$ 2.200",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Santiago+Chile&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/scl/2026-07-23/2026-08-08/",
        "passeios": [
            "Cerro San Cristóbal",
            "Vinícola Concha y Toro",
            "Esqui em Valle Nevado",
            "Mercado Central e frutos do mar",
            "Bairro Lastarria e Bellavista"
        ]
    },
    {
        "nome": "Cusco",
        "pais": "Peru",
        "descricao": "Capital do Império Inca com Machu Picchu, história milenar e gastronomia andina.",
        "hospedagem_valor": "R$ 3.800",
        "voo_valor": "R$ 2.500",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Cusco&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/cuz/2026-07-23/2026-08-08/",
        "passeios": [
            "Machu Picchu (trem panorâmico)",
            "Vale Sagrado dos Incas",
            "Plaza de Armas e Catedral",
            "Montanha Colorida (Vinicunca)",
            "San Pedro Market e culinária local"
        ]
    },
    {
        "nome": "Barcelona",
        "pais": "Espanha",
        "descricao": "Gaudí, praias mediterrâneas, tapas e uma energia vibrante na capital catalã.",
        "hospedagem_valor": "R$ 7.000",
        "voo_valor": "R$ 4.500",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Barcelona&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/bcn/2026-07-23/2026-08-08/",
        "passeios": [
            "Sagrada Família",
            "Park Güell",
            "Las Ramblas e Mercado La Boqueria",
            "Praia de Barceloneta",
            "Bairro Gótico e Catedral"
        ]
    },
    {
        "nome": "Cidade do Cabo",
        "pais": "África do Sul",
        "descricao": "Natureza espetacular com Table Mountain, pinguins e vinícolas à beira-mar.",
        "hospedagem_valor": "R$ 5.500",
        "voo_valor": "R$ 5.000",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Cape+Town&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/cpt/2026-07-23/2026-08-08/",
        "passeios": [
            "Table Mountain de teleférico",
            "Pinguins em Boulders Beach",
            "Cabo da Boa Esperança",
            "Vinícolas em Stellenbosch",
            "V&A Waterfront e Robben Island"
        ]
    },
    {
        "nome": "Aruba",
        "pais": "Aruba",
        "descricao": "Ilha feliz do Caribe com praias de areia branca, águas cristalinas e clima perfeito o ano todo.",
        "hospedagem_valor": "R$ 8.000",
        "voo_valor": "R$ 3.800",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Aruba&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/aua/2026-07-23/2026-08-08/",
        "passeios": [
            "Eagle Beach - uma das melhores praias do mundo",
            "Parque Nacional Arikok",
            "Natural Pool (Conchi)",
            "Snorkeling no naufrágio SS Antilla",
            "California Lighthouse ao pôr do sol"
        ]
    },
    {
        "nome": "Curaçao",
        "pais": "Curaçao",
        "descricao": "Casinhas coloridas, praias escondidas e mergulho espetacular no Caribe holandês.",
        "hospedagem_valor": "R$ 6.500",
        "voo_valor": "R$ 3.200",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Curacao&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/cur/2026-07-23/2026-08-08/",
        "passeios": [
            "Handelskade - casinhas coloridas de Willemstad",
            "Praia de Kenepa Grandi",
            "Mergulho no Mushroom Forest",
            "Shete Boka National Park",
            "Floating Market e Pontje (ponte flutuante)"
        ]
    },
    {
        "nome": "Bonaire",
        "pais": "Bonaire",
        "descricao": "Paraíso do mergulho com recifes de coral preservados e flamingos cor-de-rosa.",
        "hospedagem_valor": "R$ 7.000",
        "voo_valor": "R$ 3.500",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Bonaire&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/bon/2026-07-23/2026-08-08/",
        "passeios": [
            "Mergulho no Bonaire National Marine Park",
            "Lago dos flamingos (Pekelmeer)",
            "Washington Slagbaai National Park",
            "Snorkeling em 1000 Steps Beach",
            "Kite e windsurf em Lac Bay"
        ]
    },
    {
        "nome": "Panamá",
        "pais": "Panamá",
        "descricao": "Canal icônico, arranha-céus modernos, selva tropical e ilhas paradisíacas de San Blas.",
        "hospedagem_valor": "R$ 4.500",
        "voo_valor": "R$ 2.800",
        "booking_url": "https://www.booking.com/searchresults.html?ss=Panama+City&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/pty/2026-07-23/2026-08-08/",
        "passeios": [
            "Canal do Panamá (Miraflores Locks)",
            "Ilhas de San Blas",
            "Casco Viejo - centro histórico",
            "Trilha no Parque Nacional Soberanía",
            "Bocas del Toro (bate-volta de avião)"
        ]
    },
    {
        "nome": "Porto Rico",
        "pais": "Porto Rico",
        "descricao": "Fortalezas coloniais, praias caribenhas, baía bioluminescente e cultura vibrante.",
        "hospedagem_valor": "R$ 7.500",
        "voo_valor": "R$ 3.500",
        "booking_url": "https://www.booking.com/searchresults.html?ss=San+Juan+Puerto+Rico&checkin=2026-07-23&checkout=2026-08-08",
        "skyscanner_url": "https://www.skyscanner.com.br/transporte/voos/gru/sju/2026-07-23/2026-08-08/",
        "passeios": [
            "Old San Juan e Castillo San Felipe del Morro",
            "Baía Bioluminescente de Mosquito Bay",
            "El Yunque - floresta tropical",
            "Praia de Flamenco Beach (Culebra)",
            "La Placita de Santurce - vida noturna"
        ]
    },
]


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "nacionais": DESTINOS_NACIONAIS,
        "internacionais": DESTINOS_INTERNACIONAIS,
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
