from python import Python

struct StalkerEngine:
    var comments: DynamicVector[String]

    fn __init__(mut self):
        self.comments = DynamicVector[String]()
        self.comments.push_back("Notei que você se inclinou... está escondendo algo atrás da cadeira?")
        self.comments.push_back("Seu cabelo está bagunçado. O desespero está começando a aparecer?")
        self.comments.push_back("Você olha demais para o lado. Quem você acha que está ali?")
        self.comments.push_back("Sua postura está tensa. Relaxe, eu já vi tudo o que precisava.")

    fn get_creepy_observation(self) -> String:
        try:
            let random = Python.import_module("random")
            let idx = random.randint(0, len(self.comments) - 1)
            return self.comments[idx]
        except:
            return "Eu ainda estou aqui."

fn main():
    # Teste rápido
    let engine = StalkerEngine()
    print(engine.get_creepy_observation())