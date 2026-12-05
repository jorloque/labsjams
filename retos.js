// Generado por scripts/generar_retos.py. No editar a mano.
window.RETOS = [
  {
    "id": "Afina_mi_DynamoDB_Learner_Lab",
    "titulo": "Afina mi DynamoDB (Learner Lab)",
    "categoria": "Seguridad y bases de datos",
    "descripcion": "El reto adaptado a AWS Academy: mismas tres tareas de mínimo privilegio, comprobadas de verdad con una Lambda que asume LabRole con la política del alumno",
    "servicios": [
      "Amazon DynamoDB",
      "AWS IAM",
      "AWS Lambda",
      "AWS CloudFormation"
    ],
    "detalleServicios": {
      "Amazon DynamoDB": "tabla GameScores",
      "AWS IAM": "políticas de grano fino",
      "AWS Lambda": "GameApp prueba las políticas",
      "AWS CloudFormation": "despliega el escenario"
    },
    "carpeta": "Afina_mi_DynamoDB_Learner_Lab",
    "archivos": [
      "Afina_mi_DynamoDB_Learner_Lab/Afina mi DynamoDB (Learner Lab).pdf",
      "Afina_mi_DynamoDB_Learner_Lab/escenario-finegrain-dynamodb-academy.yaml"
    ]
  },
  {
    "id": "Automatizar el peering entre regiones con Step Functions y Lambda",
    "titulo": "AUTOMATE INTER-REGION PEERING",
    "categoria": "",
    "descripcion": "Automatizar el peering entre regiones con Step Functions y Lambda",
    "servicios": [],
    "detalleServicios": {},
    "carpeta": "Automatizar el peering entre regiones con Step Functions y Lambda",
    "archivos": [
      "Automatizar el peering entre regiones con Step Functions y Lambda/Automatizar el peering entre regiones con Step Functions y Lambda.pdf",
      "Automatizar el peering entre regiones con Step Functions y Lambda/tgw-peering-academy.yaml"
    ]
  },
  {
    "id": "Arquitecturaorientada a eventos con API Gateway, EventBridge Lambda",
    "titulo": "AWS SKILL BUILDER",
    "categoria": "",
    "descripcion": "Arquitectura orientada a eventos: una pizzería serverless",
    "servicios": [],
    "detalleServicios": {},
    "carpeta": "Arquitecturaorientada a eventos con API Gateway, EventBridge Lambda",
    "archivos": [
      "Arquitecturaorientada a eventos con API Gateway, EventBridge Lambda/Arquitectura orientada a eventos con API Gateway, EventBridge y Lambda.pdf",
      "Arquitecturaorientada a eventos con API Gateway, EventBridge Lambda/eda-pizza-academy.yaml"
    ]
  },
  {
    "id": "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda",
    "titulo": "La crisis de la red silenciosa",
    "categoria": "Redes y seguridad",
    "descripcion": "Una instancia Windows privada deja de comunicarse con AWS Systems Manager tras una auditoría de red: grupos de seguridad, endpoints de VPC y DNS",
    "servicios": [
      "Amazon EC2",
      "Amazon VPC",
      "AWS Systems Manager",
      "Grupos de seguridad"
    ],
    "detalleServicios": {
      "Amazon EC2": "bastión y servidor Windows",
      "Amazon VPC": "endpoints de interfaz",
      "AWS Systems Manager": "Fleet Manager",
      "Grupos de seguridad": "RDP y HTTPS 443"
    },
    "carpeta": "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda",
    "archivos": [
      "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda/Categorización de productos con Amazon Rekognition y AWS Lambda.pdf",
      "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda/La crisis de la red silenciosa  -  Reparado.pdf",
      "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda/escenario-rekognition-lambda.yaml"
    ]
  },
  {
    "id": "La_crisis_de_la_red_silenciosa",
    "titulo": "La crisis de la red silenciosa",
    "categoria": "Redes y seguridad",
    "descripcion": "Una instancia Windows privada deja de comunicarse con AWS Systems Manager tras una auditoría de red: grupos de seguridad, endpoints de VPC y DNS",
    "servicios": [
      "Amazon EC2",
      "Amazon VPC",
      "AWS Systems Manager",
      "Grupos de seguridad"
    ],
    "detalleServicios": {
      "Amazon EC2": "bastión y servidor Windows",
      "Amazon VPC": "endpoints de interfaz",
      "AWS Systems Manager": "Fleet Manager",
      "Grupos de seguridad": "RDP y HTTPS 443"
    },
    "carpeta": "La_crisis_de_la_red_silenciosa",
    "archivos": [
      "La_crisis_de_la_red_silenciosa/escenario-private-ssm-nodes.yaml"
    ]
  },
  {
    "id": "Limites_de_seguridad_para_su_VPC",
    "titulo": "Límites de seguridad para su VPC",
    "categoria": "Redes y seguridad",
    "descripcion": "Segmentar una VPC de tres niveles con grupos de seguridad y ACL de red para que cada nivel solo hable con quien debe",
    "servicios": [
      "Amazon VPC",
      "Grupos de seguridad",
      "ACL de red",
      "Amazon EC2"
    ],
    "detalleServicios": {
      "Amazon VPC": "subredes por nivel",
      "Grupos de seguridad": "firewall por instancia",
      "ACL de red": "firewall por subred",
      "Amazon EC2": "frontend, backend y base de datos"
    },
    "carpeta": "Limites_de_seguridad_para_su_VPC",
    "archivos": [
      "Limites_de_seguridad_para_su_VPC/Límites de seguridad para su VPC.pdf",
      "Limites_de_seguridad_para_su_VPC/escenario-vpc-security-boundaries.yaml"
    ]
  },
  {
    "id": "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda",
    "titulo": "ML / IA",
    "categoria": "",
    "descripcion": "Categorizar productos con Rekognition y Lambda",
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
      "Categorizacion_de_productos_con_Amazon_Rekognition_y AWS_Lambda/La crisis de la red silenciosa  -  Reparado.pdf",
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
