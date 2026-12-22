from pyramid.view import view_config
from .. import models


@view_config(route_name='matakuliah_list', request_method='GET', renderer='json')
def matakuliah_list(request):
    matakuliah = request.dbsession.query(models.Matakuliah).all()

    return {
        'status': 'success',
        'data': [mk.to_dict() for mk in matakuliah]
    }


@view_config(route_name='matakuliah_detail', request_method='GET', renderer='json')
def matakuliah_detail(request):
    matakuliah = request.dbsession.query(models.Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if matakuliah is None:
        return {
            'status': 'error',
            'message': 'Mata kuliah tidak ditemukan'
        }

    return {
        'status': 'success',
        'data': matakuliah.to_dict()
    }



@view_config(route_name='matakuliah_list', request_method='POST', renderer='json')
def matakuliah_create(request):
    data = request.json_body

    matakuliah = models.Matakuliah(
        kode_mk=data['kode_mk'],
        nama_mk=data['nama_mk'],
        sks=int(data['sks']),
        semester=int(data['semester'])
    )

    request.dbsession.add(matakuliah)
    request.dbsession.flush()

    return {
        'status': 'success',
        'message': 'Mata kuliah berhasil ditambahkan',
        'data': matakuliah.to_dict()
    }



@view_config(route_name='matakuliah_detail', request_method='PUT', renderer='json')
def matakuliah_update(request):
    matakuliah = request.dbsession.query(models.Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if matakuliah is None:
        return {
            'status': 'error',
            'message': 'Mata kuliah tidak ditemukan'
        }

    data = request.json_body

    matakuliah.kode_mk = data.get('kode_mk', matakuliah.kode_mk)
    matakuliah.nama_mk = data.get('nama_mk', matakuliah.nama_mk)
    matakuliah.sks = int(data.get('sks', matakuliah.sks))
    matakuliah.semester = int(data.get('semester', matakuliah.semester))

    return {
        'status': 'success',
        'message': 'Mata kuliah berhasil diperbarui',
        'data': matakuliah.to_dict()
    }



@view_config(route_name='matakuliah_detail', request_method='DELETE', renderer='json')
def matakuliah_delete(request):
    matakuliah = request.dbsession.query(models.Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if matakuliah is None:
        return {
            'status': 'error',
            'message': 'Mata kuliah tidak ditemukan'
        }

    request.dbsession.delete(matakuliah)

    return {
        'status': 'success',
        'message': 'Mata kuliah berhasil dihapus'
    }