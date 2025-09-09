times_serie_a = {
    "athletico paranaense": "O Athletico Paranaense é conhecido por sua Arena da Baixada e seu estilo de jogo ofensivo.",
    "atletico mineiro": "O Atlético Mineiro, o Galo, é um dos clubes mais tradicionais de Minas Gerais.",
    "bahia": "O Bahia carrega a paixão da torcida tricolor baiana na Arena Fonte Nova.",
    "botafogo": "O Botafogo é o glorioso do Rio de Janeiro, com história centenária.",
    "bragantino": "O Red Bull Bragantino vem crescendo no cenário nacional com um projeto moderno.",
    "corinthians": "O Corinthians é o Timão, dono de uma das torcidas mais fiéis do Brasil.",
    "cruzeiro": "O Cruzeiro, multicampeão brasileiro, é um orgulho de Minas Gerais.",
    "cuiaba": "O Cuiabá representa o Mato Grosso na elite do futebol nacional.",
    "flamengo": "O Flamengo é o Mengão, maior torcida do Brasil e dono de muitas conquistas.",
    "fluminense": "O Fluminense é o tricolor das Laranjeiras, campeão de grandes títulos.",
    "fortaleza": "O Fortaleza é o Leão do Pici, orgulho do futebol nordestino.",
    "gremio": "O Grêmio é o Imortal Tricolor, com grandes títulos nacionais e internacionais.",
    "internacional": "O Internacional é o Colorado gaúcho, campeão de Libertadores e Mundial.",
    "juventude": "O Juventude representa Caxias do Sul com muita garra na Série A.",
    "palmeiras": "O Palmeiras é o Verdão, detentor de vários títulos nacionais e internacionais.",
    "sao paulo": "O São Paulo é o Tricolor Paulista, campeão de três Mundiais.",
    "vitoria": "O Vitória é um dos clubes mais tradicionais da Bahia, com forte base reveladora.",
    "vasco": "O Vasco da Gama é o Gigante da Colina, com história rica e apaixonante.",
    "criciuma": "O Criciúma é o Tigre catarinense, campeão da Copa do Brasil de 1991.",
    "coritiba": "O Coritiba é o Coxa Branca, tradicional clube do Paraná."
}

def responder_time(nome):
    nome_limpo = nome.strip().lower()
    if nome_limpo in times_serie_a:
        return f"✅ {times_serie_a[nome_limpo]}"
    else:
        return "❌ Time não encontrado na Série A do Brasileirão 2025."

def main():
    time = input("Digite o nome de um time da Série A do Brasileirão 2025: ")
    print(responder_time(time))

if __name__ == "__main__":
    main()