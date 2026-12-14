from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models.transactions import Transaction
from .serializers import TransactionSerializer


@api_view(["GET"])
def transaction_list(request):
    transactions = Transaction.objects.all().order_by(
        "-transaction_date",
        "-id"
    )

    serializer = TransactionSerializer(
        transactions,
        many=True
    )
    return Response(serializer.data)

@api_view(["POST"])
def transaction_create(request):
    serializer = TransactionSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["GET"])
def transaction_detail(request, pk):
    try:
        transaction = Transaction.objects.get(pk=pk)
    except Transaction.DoesNotExist:
        return Response(
            {"error": "Transaction not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = TransactionSerializer(transaction)
    return Response(serializer.data)

@api_view(["PATCH"])
def transaction_update(request, pk):
    try:
        transaction = Transaction.objects.get(pk=pk)
    except Transaction.DoesNotExist:
        return Response(
            {"error": "Transaction not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = TransactionSerializer(
        transaction,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['DELETE'])
def transaction_delete(request, pk):
    try:
        transaction = Transaction.objects.get(pk=pk)
    except Transaction.DoesNotExist:
        return Response(
            {"error": "Transaction not fouond"},
            status=status.HTTP_404_NOT_FOUND
        )

    transaction.delete()

    return Response(
        {"message": "Transaction deleted successfully"},
        status=status.HTTP_200_OK
    )