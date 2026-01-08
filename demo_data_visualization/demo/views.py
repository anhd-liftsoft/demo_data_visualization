from django.shortcuts import render
from django.http import JsonResponse
from .handle_view.chart import Chart
import pandas as pd
from .handle_view.data_loader import load_data, get_data_stats, apply_filters
from django.core.paginator import Paginator


def _extract_filters_from_request(request):
    """Trích xuất tất cả filter parameters từ request"""
    return {
        'search': request.GET.get('search', ''),
        'open_min': request.GET.get('open_min', ''),
        'open_max': request.GET.get('open_max', ''),
        'high_min': request.GET.get('high_min', ''),
        'high_max': request.GET.get('high_max', ''),
        'low_min': request.GET.get('low_min', ''),
        'low_max': request.GET.get('low_max', ''),
        'close_min': request.GET.get('close_min', ''),
        'close_max': request.GET.get('close_max', ''),
        'volume_min': request.GET.get('volume_min', ''),
        'volume_max': request.GET.get('volume_max', ''),
    }


def _process_table_data(df, sort_by, sort_order, page_number, per_page):
    """Xử lý sorting và pagination cho table data"""
    # Apply sorting
    ascending = sort_order == 'asc'
    if sort_by in df.columns:
        df = df.sort_values(by=sort_by, ascending=ascending)

    # Pagination
    total_records = len(df)
    paginator = Paginator(df.to_dict('records'), per_page)
    page_obj = paginator.get_page(page_number)

    # Convert timestamps to readable format
    for record in page_obj.object_list:
        record['open_time'] = pd.to_datetime(record['open_time']).strftime('%Y-%m-%d %H:%M:%S')
        record['close_time'] = pd.to_datetime(record['close_time']).strftime('%Y-%m-%d %H:%M:%S')

    return page_obj, total_records, paginator


def chart_view(request):
    """View chính để render chart và table"""
    # Load data một lần duy nhất (cached)
    df = load_data()

    # Tạo chart từ data gốc
    chart_html = Chart.create_candlestick_chart(df)

    # Lấy parameters từ request
    sort_by = request.GET.get('sort_by', 'open_time')
    sort_order = request.GET.get('sort_order', 'desc')
    page_number = request.GET.get('page', 1)
    per_page = int(request.GET.get('per_page', 25))

    # Extract và apply filters
    filters = _extract_filters_from_request(request)
    df_filtered = apply_filters(df, filters)

    # Process table data
    page_obj, total_records, paginator = _process_table_data(
        df_filtered, sort_by, sort_order, page_number, per_page
    )

    # Get stats từ data gốc (cached)
    stats = get_data_stats(df)

    context = {
        'chart_html': chart_html,
        'page_obj': page_obj,
        'total_records': total_records,
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
        'has_previous': page_obj.has_previous(),
        'has_next': page_obj.has_next(),
        'previous_page': page_obj.previous_page_number() if page_obj.has_previous() else None,
        'next_page': page_obj.next_page_number() if page_obj.has_next() else None,
        'sort_by': sort_by,
        'sort_order': sort_order,
        'search_query': filters['search'],
        'per_page': per_page,
        'stats': stats,
        'filters': filters,
    }

    return render(request, 'chart.html', context)


def table_data_api(request):
    """API endpoint to return table data as JSON for AJAX requests"""
    # Load data một lần duy nhất (cached)
    df = load_data()

    # Lấy parameters từ request
    sort_by = request.GET.get('sort_by', 'open_time')
    sort_order = request.GET.get('sort_order', 'desc')
    page_number = request.GET.get('page', 1)
    per_page = int(request.GET.get('per_page', 25))

    # Extract và apply filters
    filters = _extract_filters_from_request(request)
    df_filtered = apply_filters(df, filters)

    # Process table data
    page_obj, total_records, paginator = _process_table_data(
        df_filtered, sort_by, sort_order, page_number, per_page
    )

    # Prepare response data
    response_data = {
        'success': True,
        'data': page_obj.object_list,
        'pagination': {
            'total_records': total_records,
            'current_page': page_obj.number,
            'total_pages': paginator.num_pages,
            'has_previous': page_obj.has_previous(),
            'has_next': page_obj.has_next(),
            'previous_page': page_obj.previous_page_number() if page_obj.has_previous() else None,
            'next_page': page_obj.next_page_number() if page_obj.has_next() else None,
            'per_page': per_page,
            'showing': len(page_obj.object_list)
        }
    }

    return JsonResponse(response_data)
