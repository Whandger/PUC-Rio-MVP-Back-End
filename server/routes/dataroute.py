from flask import Blueprint, request, jsonify, make_response
from sqlalchemy import text
from server import db  # Importa o db diretamente do pacote server

data_bp = Blueprint('data', __name__, url_prefix='/data')


##################################
###       SALVAR TREINO        ###
##################################
@data_bp.route("/salvar_treinos", methods=["POST"])
def salvar_treinos():
    """
Salva um treino no banco de dados
---
tags:
  - Treinos

parameters:
  - name: body
    in: body
    required: true
    schema:
      type: object
      required:
        - nome
        - exercicios
      properties:
        nome:
          type: string
          example: "Treino A"
        exercicios:
          type: array
          items:
            type: object
            properties:
              nomeExercicio:
                type: string
                example: "Supino"
              serie:
                type: integer
                example: 3
              repeticoes:
                type: integer
                example: 10

responses:
  201:
    description: Treino criado com sucesso

  400:
    description: Dados inválidos

  500:
    description: Erro interno
"""

    data = request.get_json()

    nome = data.get("nome")
    exercicios = data.get("exercicios")

    if not nome or not exercicios:
        return jsonify({"success": False, "error": "Dados inválidos"}), 400

    try:
        result = db.session.execute(
            text("""
            INSERT INTO Treino (nome_treino)
            VALUES (:nome)
            """),
            {"nome": nome}
        )

        treino_id = result.lastrowid

        for ex in exercicios:
            db.session.execute(
                text("""
                INSERT INTO Exercicios
                (id_treino, nome_exercicio, series, repeticao)
                VALUES (:treino_id, :nome_exercicio, :serie, :repeticao)
                """),
                {
                    "treino_id": treino_id,
                    "nome_exercicio": ex["nomeExercicio"],
                    "serie": ex["serie"],
                    "repeticao": ex["repeticoes"]
                }
            )

        db.session.commit()

        return jsonify({"success": True}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500


##################################
###        LER TREINOS         ###
##################################
@data_bp.route("/ler_treinos", methods=["GET"])
def ler_treinos():
    """
        Busca treinos no banco de dados
    ---
    tags:
      - Treinos
    summary: Retorna todos os treinos com seus exercícios
    description: >
      Este endpoint busca todos os treinos cadastrados e seus respectivos exercícios.
      Caso um treino não tenha exercícios, ele será retornado com a lista vazia.

    responses:
      200:
        description: Lista de treinos retornada com sucesso
        content:
          application/json:
            example:
              success: true
              data:
                - id: 1
                  nome: "Treino A"
                  exercicios:
                    - id: 1
                      nome_exercicio: "Supino"
                      series: 3
                      repeticoes: 10
                    - id: 2
                      nome_exercicio: "Agachamento"
                      series: 4
                      repeticoes: 12
                - id: 2
                  nome: "Treino B"
                  exercicios: []
      500:
        description: Erro interno no servidor
        content:
          application/json:
            example:
              success: false
              error: "Erro ao buscar dados"

    """

    try:
        result = db.session.execute(text("""
        SELECT t.id AS treino_id, t.nome_treino,
            e.id AS exercicio_id, e.nome_exercicio, e.series, e.repeticao
        FROM Treino t
        LEFT JOIN Exercicios e
        ON t.id = e.id_treino
        ORDER BY t.id, e.id
        """))

        rows = result.fetchall()

        treinos = {}

        for row in rows:
            treino_id = row[0]

            if treino_id not in treinos:
                treinos[treino_id] = {
                    "id": treino_id,
                    "nome": row[1],
                    "exercicios": []
                }

            if row[2]:
                treinos[treino_id]["exercicios"].append({
                    "id": row[2],
                    "nome_exercicio": row[3],
                    "series": row[4],
                    "repeticoes": row[5]
                })

        return jsonify({
            "success": True,
            "data": list(treinos.values())
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

##################################
###       DELETAR TREINO       ###
##################################

@data_bp.route("/deletar_treino/<int:id>", methods=["DELETE"])
def deletar_treino(id):
    """
       Deleta treino inteiro por id
    ---
    tags:
      - Treinos
    summary: Deleta um treino pelo ID
    description: >
      Remove um treino do banco de dados com base no ID informado.
      Caso o treino não exista, a operação ainda será executada sem erro explícito.

    parameters:
      - name: id
        in: path
        required: true
        description: ID do treino a ser deletado
        schema:
          type: integer
          example: 1

    responses:
      200:
        description: Treino deletado com sucesso
        content:
          application/json:
            example:
              success: true

      500:
        description: Erro interno no servidor
        content:
          application/json:
            example:
              success: false
              error: "Erro ao deletar treino"
    """
    try:
        db.session.execute(
            text("DELETE FROM Treino WHERE id = :id"),
            {"id": id}
        )
        db.session.commit()
        return jsonify({"success": True})
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

##################################
###      ATUALIZAR TREINO      ###
##################################

@data_bp.route("/atualizar_treino/<int:idExercicio>", methods=["PUT"])
def atualizar_treino(idExercicio):
    """
    Atualiza exercicio inteiro por id de exercicio
    ---
    tags:
      - Treinos
    summary: Atualiza um exercício pelo ID
    description: Atualiza os dados de um exercício com base no ID informado.

    parameters:
      - name: idExercicio
        in: path
        required: true
        type: integer
        description: ID do exercício

      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - nome_exercicio
            - serie
            - repeticao
          properties:
            nome_exercicio:
              type: string
              example: "Supino Inclinado"
            serie:
              type: integer
              example: 4
            repeticao:
              type: integer
              example: 12

    responses:
      200:
        description: Exercício atualizado com sucesso
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: true

      400:
        description: Dados inválidos

      500:
        description: Erro interno no servidor
    """
    data = request.get_json()

    nome_exercicio = data.get("nome_exercicio")
    serie = data.get("serie")
    repeticao = data.get("repeticao")

    try:
        db.session.execute(
            text(
                """UPDATE Exercicios
                SET nome_exercicio = :nome_exercicio, series = :serie, repeticao = :repeticao
                WHERE id = :id
                """),
                {
                    "id": idExercicio,
                    "nome_exercicio": nome_exercicio,
                    "serie": serie,
                    "repeticao": repeticao
                }
        )

        db.session.commit()
        return jsonify({"success": True})
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500
