
targetScope = 'resourceGroup'

@description('Ubicación de los recursos')
param location string = resourceGroup().location

@description('Ambiente del proyecto')
@allowed([
  'dev'
  'prod'
])
param environment string = 'dev'

@description('Nombre de Storage Account existente')
param storageAccountName string = 'cca4ne3jcgsfwjw'

@description('Nombre del namespace de Service Bus existente')
param serviceBusNamespaceName string = 'sb-campus-continuo-dev'

// Etiquetas comunes
var commonTags = {
  Proyecto: 'CampusContinuo'
  Ambiente: environment == 'prod' ? 'Produccion' : 'Desarrollo'
  Responsable: 'EquipoCampus'
  project: 'campus-continuo'
  environment: environment
  managedBy: 'bicep'
  owner: 'student'
}

// Azure Storage Account
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-05-01' = {
  name: storageAccountName
  location: location
  tags: commonTags
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    minimumTlsVersion: 'TLS1_2'
    supportsHttpsTrafficOnly: true
    allowBlobPublicAccess: false
    allowSharedKeyAccess: true
  }
}

// Servicio Blob
resource blobService 'Microsoft.Storage/storageAccounts/blobServices@2023-05-01' = {
  parent: storageAccount
  name: 'default'
  properties: {
    deleteRetentionPolicy: {
      enabled: false
      allowPermanentDelete: false
    }
  }
}

// Contenedor de documentos
resource documentsContainer 'Microsoft.Storage/storageAccounts/blobServices/containers@2023-05-01' = {
  parent: blobService
  name: 'documentos'
  properties: {
    publicAccess: 'None'
    defaultEncryptionScope: '$account-encryption-key'
    denyEncryptionScopeOverride: false
  }
}

// Servicio de tablas
resource tableService 'Microsoft.Storage/storageAccounts/tableServices@2023-05-01' = {
  parent: storageAccount
  name: 'default'
}

// Tabla de solicitudes
resource requestsTable 'Microsoft.Storage/storageAccounts/tableServices/tables@2023-05-01' = {
  parent: tableService
  name: 'solicitudes'
}

// Namespace de Service Bus
resource serviceBus 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
  name: serviceBusNamespaceName
  location: location
  tags: commonTags
  sku: {
    name: 'Basic'
    tier: 'Basic'
  }
}

// Cola de solicitudes
resource requestsQueue 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
  parent: serviceBus
  name: 'cola-solicitudes'
  properties: {
    autoDeleteOnIdle: 'P10675199DT2H48M5.4775807S'
    deadLetteringOnMessageExpiration: false
    defaultMessageTimeToLive: 'P1D'
    duplicateDetectionHistoryTimeWindow: 'PT10M'
    enableBatchedOperations: true
    enableExpress: false
    enablePartitioning: false
    lockDuration: 'PT1M'
    maxDeliveryCount: 5
    maxMessageSizeInKilobytes: 256
    maxSizeInMegabytes: 1024
    requiresDuplicateDetection: false
    requiresSession: false
    status: 'Active'
  }
}

// Salidas
output storageAccountName string = storageAccount.name
output serviceBusNamespace string = serviceBus.name
output queueName string = requestsQueue.name
