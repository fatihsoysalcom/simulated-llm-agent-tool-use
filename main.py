import json

# --- Simulated Tools ---
# This dictionary holds our available "tools".
# In a real agent, these would be actual API wrappers or functions.
available_tools = {
    "get_current_weather": {
        "description": "Belirli bir konum için güncel hava durumunu döndürür. 'location' parametresi gereklidir.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {"type": "string", "description": "Şehir adı, örn. 'Ankara'"}
            },
            "required": ["location"]
        },
        "function": lambda location: f"Şu anda {location} şehrinde güneşli ve 25°C." if location else "Konum belirtilmedi."
    },
    "get_stock_price": {
        "description": "Belirli bir hisse senedinin güncel fiyatını döndürür. 'symbol' parametresi gereklidir.",
        "parameters": {
            "type": "object",
            "properties": {
                "symbol": {"type": "string", "description": "Hisse senedi sembolü, örn. 'AAPL'"}
            },
            "required": ["symbol"]
        },
        "function": lambda symbol: f"{symbol} hisse senedi şu anda 175.50 USD." if symbol else "Sembol belirtilmedi."
    }
}

# --- Simulated LLM Agent ---
def simulated_llm_agent(user_query: str) -> str:
    """
    Simüle edilmiş bir LLM ajanı, kullanıcı sorgusuna göre araç çağırma kararı verir.
    Bu örnek, makalede bahsedilen 'araç çağırma reddetmeleri'ni ve başarılı çağrıları gösterir.
    """
    print(f"Kullanıcı sorgusu: '{user_query}'")

    # Basit anahtar kelime eşleştirme ile araç çağırma niyeti tespiti
    # Gerçek bir LLM burada çok daha karmaşık bir doğal dil anlama yeteneği kullanır.
    if "hava durumu" in user_query.lower() or "hava nasıl" in user_query.lower():
        # LLM hava durumu aracını kullanmaya karar verdi
        print("-> LLM: 'hava durumu' aracı kullanılması gerektiğini tespit etti.")
        try:
            # Konumu sorgudan çıkarmaya çalış
            location_keywords = ["nerede", "hangi şehirde", "için"]
            location = None
            for keyword in location_keywords:
                if keyword in user_query.lower():
                    parts = user_query.lower().split(keyword)
                    if len(parts) > 1:
                        # Basit bir konum çıkarma denemesi
                        potential_location = parts[1].strip().split(' ')[0].replace('?', '').replace('.', '')
                        if potential_location and len(potential_location) > 2: # Basit bir doğrulama
                            location = potential_location.capitalize()
                            break
            
            if location:
                # Başarılı araç çağırma simülasyonu
                print(f"-> LLM: 'get_current_weather' aracını '{location}' konumuyla çağırıyor.")
                tool_output = available_tools["get_current_weather"]["function"](location)
                return f"Ajanın cevabı (araç kullanıldı): {tool_output}"
            else:
                # Araç çağrısı reddi simülasyonu: Konum eksikliği
                # Bu, makalede bahsedilen "araç çağırma reddetmeleri"ne bir örnektir.
                # LLM, aracı kullanmak istese de gerekli parametreyi çıkaramadığı için reddeder.
                print("-> LLM: 'get_current_weather' aracı için gerekli 'location' parametresi bulunamadı.")
                return "Ajanın cevabı (araç reddi): Hava durumu bilgisini almak için bir konum belirtmelisiniz."
        except Exception as e:
            # Hata durumunda araç çağrısı reddi
            print(f"-> LLM: 'get_current_weather' aracı çağrılırken bir hata oluştu: {e}")
            return "Ajanın cevabı (araç reddi): Hava durumu bilgisini alırken bir sorun oluştu."

    elif "hisse senedi" in user_query.lower() or "hisse fiyatı" in user_query.lower():
        print("-> LLM: 'hisse senedi' aracı kullanılması gerektiğini tespit etti.")
        try:
            # Sembolü sorgudan çıkarmaya çalış
            symbol = None
            # Basit bir sembol çıkarma (örn: "AAPL hisse senedi")
            parts = user_query.upper().split(" HİSSE")
            if len(parts) > 0 and len(parts[0].split(' ')) > 0:
                potential_symbol = parts[0].split(' ')[-1].strip()
                if len(potential_symbol) <= 5 and potential_symbol.isalpha(): # Basit doğrulama
                    symbol = potential_symbol

            if symbol:
                print(f"-> LLM: 'get_stock_price' aracını '{symbol}' sembolüyle çağırıyor.")
                tool_output = available_tools["get_stock_price"]["function"](symbol)
                return f"Ajanın cevabı (araç kullanıldı): {tool_output}"
            else:
                # Araç çağrısı reddi simülasyonu: Sembol eksikliği
                print("-> LLM: 'get_stock_price' aracı için gerekli 'symbol' parametresi bulunamadı.")
                return "Ajanın cevabı (araç reddi): Hisse senedi fiyatını almak için bir sembol (örn. AAPL) belirtmelisiniz."
        except Exception as e:
            print(f"-> LLM: 'get_stock_price' aracı çağrılırken bir hata oluştu: {e}")
            return "Ajanın cevabı (araç reddi): Hisse senedi fiyatını alırken bir sorun oluştu."

    else:
        # LLM herhangi bir aracı kullanmaya gerek görmedi
        print("-> LLM: Herhangi bir araç çağırma niyeti tespit edilmedi.")
        return "Ajanın cevabı (araç kullanılmadı): Üzgünüm, bu konuda size yardımcı olabilecek bir aracım yok veya sorunuzu anlayamadım."

# --- Örnek Kullanım ---
if __name__ == "__main__":
    print("--- Yapay Zeka Ajanı ve Araç Kullanımı Simülasyonu ---")
    print("Makalede bahsedilen 'araç çağırma reddetmeleri' ve başarılı araç kullanımlarını gösterir.\n")

    # Başarılı hava durumu aracı çağırma
    print("Senaryo 1: Başarılı hava durumu aracı çağırma")
    response1 = simulated_llm_agent("Ankara'da hava durumu nasıl?")
    print(response1)
    print("-" * 50 + "\n")

    # Hava durumu aracı çağrısı reddi (eksik parametre)
    print("Senaryo 2: Hava durumu aracı çağrısı reddi (konum belirtilmedi)")
    response2 = simulated_llm_agent("Hava durumu ne?")
    print(response2)
    print("-" * 50 + "\n")

    # Başarılı hisse senedi aracı çağırma
    print("Senaryo 3: Başarılı hisse senedi aracı çağırma")
    response3 = simulated_llm_agent("AAPL hisse senedi fiyatı ne kadar?")
    print(response3)
    print("-" * 50 + "\n")

    # Hisse senedi aracı çağrısı reddi (eksik parametre)
    print("Senaryo 4: Hisse senedi aracı çağrısı reddi (sembol belirtilmedi)")
    response4 = simulated_llm_agent("Hisse senedi fiyatı ne kadar?")
    print(response4)
    print("-" * 50 + "\n")

    # Araç kullanımına gerek olmayan genel bir sorgu
    print("Senaryo 5: Araç kullanımına gerek olmayan genel sorgu")
    response5 = simulated_llm_agent("Bugün günlerden ne?")
    print(response5)
    print("-" * 50 + "\n")

    # Anlaşılmayan veya desteklenmeyen bir sorgu
    print("Senaryo 6: Anlaşılmayan veya desteklenmeyen bir sorgu")
    response6 = simulated_llm_agent("Bana bir yemek tarifi ver.")
    print(response6)
    print("-" * 50 + "\n")