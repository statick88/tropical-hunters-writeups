# Double Free

- **Categoría:** Pwn — 200 pts
- **Autor:** emanuelle
- **Servicio:** `nc chals.tropicalhunters.com 9009`
- **Flag:** `TH{hOFCRDxLA7lQWmtlgevzLsu2}`

## Vulnerabilidad

El asignador mantiene una lista de ranuras liberadas, pero `release_slot()` no verifica si una ranura ya estaba marcada como libre. La ranura temporal `0` existe al inicio, así que puede liberarse dos veces y quedar duplicada en la free-list.

```c
release_slot(0);
release_slot(0); // duplicado no detectado
```

Las dos llamadas posteriores a `allocate_slot()` extraen el mismo índice y devuelven dos punteros que aliasan `slots[0]`.

## Explotación

Primera entrada, para liberar dos veces la ranura 0:

```text
0 0
```

El programa asigna dos insignias que ahora comparten memoria. Inicializa la segunda a cero y después solicita el nivel de la nueva insignia. Al escribir mediante el primer puntero se modifica la misma celda que la insignia auditora:

```text
1337
```

La comprobación de la insignia auditora observa entonces el valor `1337` y llama a `print_flag`.

## Mitigación

Una ranura necesita un estado de asignación explícito. `release_slot()` debe rechazar una segunda liberación y no insertar dos veces el mismo índice en la free-list. Las asignaciones deben invalidar de forma coherente el estado anterior para que un objeto liberado no conserve referencias utilizables.
