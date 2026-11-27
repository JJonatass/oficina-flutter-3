# Gabarito da Aula 64

## destino, presentear e falaDeHoje

```dart
Compromisso destino(String diaSemana, String clima, int minutos) {
    final agenda = agendas['${diaSemana}_$clima'] ?? agendas[diaSemana] ?? agendas['padrao']!;
    var atual = agenda.first;
    for (final c in agenda) {
      if (c.minutos <= minutos) atual = c;
    }
    return atual;
  }

  int presentear(String item, {required bool aniversarioHoje}) {
    if (presentesSemana >= 2 && !aniversarioHoje) return 0;
    var d = amados.contains(item) ? 80 : gostados.contains(item) ? 45 : detestados.contains(item) ? -40 : 20;
    if (aniversarioHoje) d *= 8;
    presentesSemana++;
    pontos = (pontos + d).clamp(0, 2500);
    return d;
  }

  Fala falaDeHoje({required String estacao, required String clima, required int diaSemana}) {
    final validas = falas.where((f) =>
        (f.estacao == null || f.estacao == estacao) &&
        (f.clima == null || f.clima == clima) &&
        (f.diaSemana == null || f.diaSemana == diaSemana) &&
        coracoes >= f.coracoes).toList();
    validas.sort((a, b) => b.especificidade.compareTo(a.especificidade));
    return validas.isEmpty ? falas.first : validas.first;
  }
// NovaHora: v.destino(...) mudou? se o vizinho está no mapa atual, A* até lá; senão, teleporta.
// NovoDia: conversouHoje = false; segunda-feira zera presentesSemana.
```
