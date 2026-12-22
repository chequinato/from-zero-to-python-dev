"""
FASE 17 | 82 - AWS SNS
========================================================================

EM UMA FRASE: Envia uma mensagem para vários inscritos.

CONCEITO
  SNS é um serviço de mensageria pub/sub totalmente gerenciado que permite
  enviar mensagens para múltiplos assinantes de forma escalável.

  Atenção: precisa de credenciais (aws configure) e de uma região definida.
  As funções que criam ou apagam mexem na sua conta de verdade e podem gerar custo.

NESTE ARQUIVO
  1. Criar tópico
  2. Listar tópicos
  3. Assinar tópico
  4. Listar assinaturas
  5. Publicar mensagem
  6. Deletar assinatura
  7. Deletar tópico
  8. SMS
  9. Email
  10. Platform applications
  11. Atributos do tópico
  12. Exemplos de atributos
  13. Melhores práticas
"""

import boto3
import json
from botocore.exceptions import ClientError

# Inicializar cliente SNS
sns_client = boto3.client('sns')


# ----------------------------------------------------------------------
# 1. Criar tópico
# ----------------------------------------------------------------------

def create_topic(topic_name, attributes=None):
    """Cria um novo tópico SNS"""
    try:
        params = {'Name': topic_name}
        
        if attributes:
            params['Attributes'] = attributes
        
        response = sns_client.create_topic(**params)
        topic_arn = response['TopicArn']
        
        print(f"Tópico {topic_name} criado com sucesso!")
        print(f"ARN: {topic_arn}")
        
        return topic_arn
    except ClientError as e:
        print(f"Erro ao criar tópico: {e}")


# ----------------------------------------------------------------------
# 2. Listar tópicos
# ----------------------------------------------------------------------

def list_topics():
    """Lista todos os tópicos SNS"""
    try:
        response = sns_client.list_topics()
        topics = response['Topics']
        print(f"Total de tópicos: {len(topics)}")
        for topic in topics:
            print(f"- {topic['TopicArn']}")
        return topics
    except ClientError as e:
        print(f"Erro ao listar tópicos: {e}")


# ----------------------------------------------------------------------
# 3. Assinar tópico
# ----------------------------------------------------------------------

def subscribe_topic(topic_arn, protocol, endpoint, attributes=None):
    """Assina um endpoint a um tópico"""
    try:
        params = {
            'TopicArn': topic_arn,
            'Protocol': protocol,  # 'email', 'sms', 'http', 'https', 'lambda', 'sqs'
            'Endpoint': endpoint
        }
        
        if attributes:
            params['Attributes'] = attributes
        
        response = sns_client.subscribe(**params)
        subscription_arn = response['SubscriptionArn']
        
        print(f"Assinatura criada! ARN: {subscription_arn}")
        return subscription_arn
    except ClientError as e:
        print(f"Erro ao assinar tópico: {e}")


# ----------------------------------------------------------------------
# 4. Listar assinaturas
# ----------------------------------------------------------------------

def list_subscriptions(topic_arn=None):
    """Lista assinaturas de um tópico ou todas"""
    try:
        if topic_arn:
            response = sns_client.list_subscriptions_by_topic(TopicArn=topic_arn)
        else:
            response = sns_client.list_subscriptions()
        
        subscriptions = response['Subscriptions']
        print(f"Total de assinaturas: {len(subscriptions)}")
        
        for sub in subscriptions:
            print(f"- Protocol: {sub['Protocol']}")
            print(f"  Endpoint: {sub['Endpoint']}")
            print(f"  Status: {sub['SubscriptionArn']}")
        
        return subscriptions
    except ClientError as e:
        print(f"Erro ao listar assinaturas: {e}")


# ----------------------------------------------------------------------
# 5. Publicar mensagem
# ----------------------------------------------------------------------

def publish_message(topic_arn, message, subject=None, message_attributes=None):
    """Publica uma mensagem em um tópico"""
    try:
        if isinstance(message, dict):
            message = json.dumps(message)
        
        params = {
            'TopicArn': topic_arn,
            'Message': message
        }
        
        if subject:
            params['Subject'] = subject
        
        if message_attributes:
            params['MessageAttributes'] = message_attributes
        
        response = sns_client.publish(**params)
        message_id = response['MessageId']
        
        print(f"Mensagem publicada com sucesso! ID: {message_id}")
        return message_id
    except ClientError as e:
        print(f"Erro ao publicar mensagem: {e}")


# ----------------------------------------------------------------------
# 6. Deletar assinatura
# ----------------------------------------------------------------------

def unsubscribe(subscription_arn):
    """Cancela uma assinatura"""
    try:
        sns_client.unsubscribe(SubscriptionArn=subscription_arn)
        print(f"Assinatura {subscription_arn} cancelada!")
    except ClientError as e:
        print(f"Erro ao cancelar assinatura: {e}")


# ----------------------------------------------------------------------
# 7. Deletar tópico
# ----------------------------------------------------------------------

def delete_topic(topic_arn):
    """Deleta um tópico SNS"""
    try:
        sns_client.delete_topic(TopicArn=topic_arn)
        print(f"Tópico {topic_arn} deletado!")
    except ClientError as e:
        print(f"Erro ao deletar tópico: {e}")


# ----------------------------------------------------------------------
# 8. SMS
# ----------------------------------------------------------------------

def send_sms(phone_number, message):
    """Envia uma mensagem SMS"""
    try:
        response = sns_client.publish(
            PhoneNumber=phone_number,
            Message=message
        )
        print(f"SMS enviado! ID: {response['MessageId']}")
        return response['MessageId']
    except ClientError as e:
        print(f"Erro ao enviar SMS: {e}")


# ----------------------------------------------------------------------
# 9. Email
# ----------------------------------------------------------------------

def send_email(topic_arn, subject, message):
    """
    Envia um email para todos os inscritos no tópico.

    O SNS não manda email direto para um endereço: a pessoa precisa
    assinar o tópico com protocolo 'email' e confirmar a assinatura.
    Para email avulso, o serviço certo é o AWS SES.
    """
    return publish_message(topic_arn, message, subject=subject)


# ----------------------------------------------------------------------
# 10. Platform applications
# ----------------------------------------------------------------------

def create_platform_application(platform_name, platform, credentials):
    """Cria uma aplicação de plataforma (APNS, GCM, etc)"""
    try:
        response = sns_client.create_platform_application(
            Name=platform_name,
            Platform=platform,  # 'APNS', 'APNS_SANDBOX', 'GCM', 'ADM'
            PlatformPrincipal=credentials.get('principal'),
            PlatformCredential=credentials.get('credential')
        )
        print(f"Aplicação de plataforma {platform_name} criada!")
        return response
    except ClientError as e:
        print(f"Erro ao criar aplicação de plataforma: {e}")


# ----------------------------------------------------------------------
# 11. Atributos do tópico
# ----------------------------------------------------------------------

def set_topic_attributes(topic_arn, attribute_name, attribute_value):
    """Define atributos do tópico"""
    try:
        sns_client.set_topic_attributes(
            TopicArn=topic_arn,
            AttributeName=attribute_name,
            AttributeValue=attribute_value
        )
        print(f"Atributo {attribute_name} definido!")
    except ClientError as e:
        print(f"Erro ao definir atributo: {e}")


# ----------------------------------------------------------------------
# 12. Exemplos de atributos
# ----------------------------------------------------------------------

# Tópico com criptografia
ENCRYPTED_TOPIC_ATTRIBUTES = {
    'KmsMasterKeyId': 'alias/aws/sns'  # KMS key para criptografia
}

# Tópico com delivery de falhas
FAILURE_FEEDBACK_ATTRIBUTES = {
    'ApplicationSuccessFeedbackRoleArn': 'arn:aws:iam::123456789012:role/SNSFailureFeedback',
    'ApplicationFailureFeedbackRoleArn': 'arn:aws:iam::123456789012:role/SNSFailureFeedback'
}


# ----------------------------------------------------------------------
# 13. Melhores práticas
# ----------------------------------------------------------------------

"""
MELHORES PRÁTICAS SNS:

1. Use tópicos para pub/sub e filas SQS para processamento assíncrono
2. Implemente dead-letter queues para mensagens que falham
3. Use message attributes para filtragem e roteamento
4. Configure IAM policies para controle de acesso granular
5. Use criptografia com KMS para mensagens sensíveis
6. Monitore com CloudWatch métricas (NumberOfNotificationsDelivered, etc)
7. Use server-side encryption para tópicos sensíveis
8. Configure delivery retries e feedback
9. Use tags para organizar tópicos por ambiente/projeto
10. Valide endpoints antes de assinar (especialmente email)
"""

if __name__ == "__main__":
    print("=== AWS SNS Examples ===\n")
    
    # Listar tópicos existentes
    print("Tópicos SNS existentes:")
    list_topics()
    
    # Exemplo de criação de tópico
    # topic_arn = create_topic("meu-topico")
    
    # Exemplo de assinatura
    # subscribe_topic(topic_arn, "email", "usuario@example.com")
    
    # Exemplo de publicação
    # publish_message(topic_arn, {"message": "Olá SNS!"}, "Assunto da mensagem")


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Qual a diferença entre SNS e SQS?
# R: SNS distribui para muitos na hora (pub/sub); SQS guarda na fila até alguém processar.
#
# P: O SNS manda email para qualquer endereço?
# R: Não, só para quem assinou o tópico e confirmou. Email avulso é com o SES.
