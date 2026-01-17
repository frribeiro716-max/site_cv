from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# Caminho base do projeto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def index():

    dados_cv = {
        "curriculo": {
            "nome": "Francisco Ribeiro",
            "contactos": {
                "telefone": "932324537",
                "email": "frribeiro1@hotmail.com",
                "morada": "2840-616 Rua Mário Ramalhete Oliveira nº1 5º Esq"
            },
            "perfil": (
                "Estou a tirar um curso de programação com o objetivo de ingressar numa área "
                "que realmente me entusiasma. Tenho interesse em trabalhar como desenvolvedor, "
                "com foco em Python, C, C++, COBOL e C#, além de competências em SQL. "
                "Procuro consolidar conhecimentos sólidos que me permitam criar soluções "
                "eficientes, resolver problemas complexos e evoluir continuamente no mundo da tecnologia."
            ),
            "competencias": [
                "Microsoft Office (Excel, Word, PowerPoint, Publisher)",
                "Web Design",
                "Planeamento estratégico",
                "Gestão de equipas e operações",
                "Controlo de stock",
                "Análise de mercado",
                "Estratégias de marketing",
                "Organização de inaugurações de lojas",
                "Gestão de projetos",
                "Liderança de equipas multifuncionais",
                "Gestão de recursos humanos",
                "Tomada de decisões estratégicas",
                "Motivação de equipas",
                "Análise financeira",
                "Negociação e resolução de conflitos",
                "Desenvolvimento de negócios",
                "Tecnologias de informação",
                "Análise de dados e KPIs",
                "Gestão de orçamentos"
            ],
            "experiencia_profissional": [
                {
                    "cargo": "Coordenador Regional",
                    "empresa": "SONAE",
                    "periodo": "Abril 2023 - Novembro 2024",
                    "responsabilidades": [
                        "Coordenação de 12 lojas Continente Bom Dia Sul",
                        "Garantir execução de processos de loja",
                        "Gestão de apresentação e plano promocional",
                        "Alinhamento estratégico (vendas, pessoal, quebras, etc.)",
                        "Análise financeira e relatórios para Direção de Operações",
                        "Gestão de equipas multidisciplinares",
                        "Planeamento e gestão de orçamento",
                        "Responsável por área comercial, vendas, produção e distribuição"
                    ]
                },
                {
                    "cargo": "Gerente de Loja",
                    "empresa": "SONAE - Sobreda",
                    "periodo": "Jan 2020 - Abr 2023",
                    "responsabilidades": [
                        "Liderança da equipa e gestão operacional",
                        "Supervisão de vendas e atendimento ao cliente",
                        "Gestão de inventários",
                        "Implementação de políticas operacionais",
                        "Supervisão diária da loja"
                    ]
                },
                {
                    "cargo": "Gerente de Loja",
                    "empresa": "SONAE - Charneca da Caparica",
                    "periodo": "Jan 2016 - Jan 2020",
                    "responsabilidades": [
                        "Inauguração da loja",
                        "Gestão estratégica de vendas",
                        "Gestão de equipa e operações",
                        "Controlo de stocks e inventários",
                        "Análise de tendências de mercado"
                    ]
                },
                {
                    "cargo": "Gerente de Loja",
                    "empresa": "SONAE - Barreiro",
                    "periodo": "Jan 2012 - Jan 2016",
                    "responsabilidades": [
                        "Gestão de equipas",
                        "Gestão operacional e financeira",
                        "Implementação de políticas operacionais",
                        "Auditoria interna"
                    ]
                },
                {
                    "cargo": "Gerente de Loja",
                    "empresa": "SONAE - Laranjeiro",
                    "periodo": "Jan 2009 - Jan 2012",
                    "responsabilidades": [
                        "Gestão de equipas",
                        "Inventários",
                        "Gestão de vendas e operações",
                        "Análise de desempenho"
                    ]
                },
                {
                    "cargo": "Coordenador de Frutas e Legumes",
                    "empresa": "SONAE - Matosinhos",
                    "periodo": "Jan 2004 - Jan 2005",
                    "responsabilidades": [
                        "Gestão da secção de frutas e legumes",
                        "Gestão de orçamentos e inventários",
                        "Implementação de HACCP",
                        "Coordenação da área de frescos"
                    ]
                },
                {
                    "cargo": "Chefe de Frescos",
                    "empresa": "SONAE - Madeira",
                    "periodo": "Fev 2002 - Jan 2004",
                    "responsabilidades": [
                        "Atendimento ao cliente",
                        "Gestão de equipa",
                        "Gestão de conflitos",
                        "Organização do trabalho diário"
                    ]
                }
            ],
            "formacao": [
                {
                    "curso": "Licenciatura em Gestão e Marketing",
                    "instituicao": "Instituto Politécnico de Setúbal",
                    "periodo": "1996 - 2001"
                },
                {
                    "curso": "Curso Profissional de Programação (Nível 4, IEFP)",
                    "inicio": "Junho 2025",
                    "conteudos": [
                        "Algoritmos e estruturas de dados",
                        "COBOL, C, C++, Visual Basic .NET, C#, ASP.NET Core MVC",
                        "SQL e administração de bases de dados",
                        "Java e serviços web",
                        "Python avançado",
                        "Análise de sistemas",
                        "Segurança no desenvolvimento",
                        "Projeto integrador"
                    ]
                }
            ],
            "certificados": [
                "Mergulho recreacional (PADI Open Water Advanced)",
                "Curso de Web Design (Director 7)",
                "Curso de informática (Lotus 123, HTML)",
                "Formação em Higiene e Segurança no Trabalho (SONAE)",
                "Formação de Líderes (SONAE)",
                "HACCP"
            ],
            "idiomas": ["Inglês"],
            "interesses": [
                "Mergulho recreativo",
                "Leitura",
                "Programação Python"
            ]
        }
    }

    return render_template("index.html", cv=dados_cv)


@app.route("/curriculo")
def curriculo_pdf():
    return send_from_directory(BASE_DIR, "curriculo.pdf")


if __name__ == "__main__":
    app.run(debug=True)