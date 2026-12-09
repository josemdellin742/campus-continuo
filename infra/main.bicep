
targetScope = 'resourceGroup'

@description('Nombre del ambiente')
@allowed([
  'dev'
  'prod'
])
param environment string = 'dev'

@description('Ubicación de los recursos')
param location string = resourceGroup().location

var projectName = 'campus-continuo'

var commonTags = {
  project: projectName
  environment: environment
  managedBy: 'bicep'
  owner: 'student'
}

resource storageAccount 'Microsoft.Storage/storageAccounts@2023-05-01' = {
  name: 'cc${uniqueString(resourceGroup().id)}'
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

output storageAccountName string = storageAccount.name
output deploymentLocation string = location
