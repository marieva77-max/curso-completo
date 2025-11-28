Feature: Probando la API de Placeholder


    Background:
        Given la API está disponible


    Scenario: Obtener post
        Given la API de Placeholder está disponible
        When hago GET a "/posts"
        Then el status debe ser 200


    Scenario Outline: Probar diferentes endpoints
        When hago GET a "<endpoint>"
        Then el status debe ser <status>

        Examples:
        |endpoint    | status |
        |"/posts/1"  | 200    |
        |"/users"    | 200    |
        |"/invalid   | 404    |
    
    Scenario: Crear post con tabla
        When hago POST a "/posts" con:
            |title | Mi título |
            |body | el contenido |
            |userId | 1 |
        Then el status debe ser 201

