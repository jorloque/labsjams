// Generado por scripts/generar_retos.py. No editar a mano.
window.RETOS = [
  {
    "id": "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda",
    "titulo": "Categorizar productos con Rekognition y Lambda",
    "categoria": "ML / IA",
    "descripcion": "Cada foto que se sube a S3 dispara una Lambda que la clasifica con IA y guarda la categoría en DynamoDB",
    "servicios": [
      "Amazon S3",
      "AWS Lambda",
      "Amazon Rekognition",
      "Amazon DynamoDB"
    ],
    "detalleServicios": {},
    "carpeta": "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda",
    "archivos": [
      "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda/Categorización de productos con Amazon Rekognition y AWS Lambda.pdf",
      "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda/escenario-rekognition-lambda.yaml"
    ]
  },
  {
    "id": "Prepararse_para_fallar",
    "titulo": "Prepararse para fallar",
    "categoria": "Equilibrio de carga",
    "descripcion": "Alta disponibilidad de una web con Application Load Balancer y dos instancias EC2 en zonas distintas",
    "servicios": [
      "Amazon EC2",
      "Elastic Load Balancing (ALB)",
      "Grupos de destino"
    ],
    "detalleServicios": {
      "Amazon EC2": "servidores web",
      "Elastic Load Balancing (ALB)": "reparte el tráfico",
      "Grupos de destino": "registro y health checks"
    },
    "carpeta": "Prepararse_para_fallar",
    "archivos": [
      "Prepararse_para_fallar/Prepararse para fallar alta disponibilidad con ALB.pdf",
      "Prepararse_para_fallar/escenario-alb-failover.yaml"
    ]
  }
];
