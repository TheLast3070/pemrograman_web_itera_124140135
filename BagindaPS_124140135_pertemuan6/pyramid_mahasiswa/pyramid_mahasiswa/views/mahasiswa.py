from datetime import date
from pyramid.view import view_config
from pyramid.response import Response
from .. import models


@view_config(route_name='mahasiswa_list', request_method='GET', renderer='json')
def mahasiswa_list(request):
    mahasiswa = request.dbsession.query(models.Mahasiswa).all()
    return {
        'status': 'success',
        'data': [m.to_dict() for m in mahasiswa]
    }

@view_config(route_name='mahasiswa_detail', request_method='GET', renderer='json')
def mahasiswa_detail(request):
    mahasiswa = request.dbsession.query(models.Mahasiswa).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if mahasiswa is None:
        return {
            'status': 'error',
            'message': 'Mahasiswa tidak ditemukan'
        }

    return {
        'status': 'success',
        'data': mahasiswa.to_dict()
    }


@view_config(route_name='mahasiswa_list', request_method='POST', renderer='json')
def mahasiswa_create(request):
    data = request.json_body

    mahasiswa = models.Mahasiswa(
        nim=data['nim'],
        nama=data['nama'],
        jurusan=data['jurusan'],
        tanggal_lahir=date.fromisoformat(data['tanggal_lahir']) if data.get('tanggal_lahir') else None,
        alamat=data.get('alamat')
    )

    request.dbsession.add(mahasiswa)
    request.dbsession.flush()

    return {
        'status': 'success',
        'message': 'Mahasiswa berhasil ditambahkan',
        'data': mahasiswa.to_dict()
    }


@view_config(route_name='mahasiswa_detail', request_method='PUT', renderer='json')
def mahasiswa_update(request):
    mahasiswa = request.dbsession.query(models.Mahasiswa).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if mahasiswa is None:
        return {
            'status': 'error',
            'message': 'Mahasiswa tidak ditemukan'
        }

    data = request.json_body

    mahasiswa.nim = data.get('nim', mahasiswa.nim)
    mahasiswa.nama = data.get('nama', mahasiswa.nama)
    mahasiswa.jurusan = data.get('jurusan', mahasiswa.jurusan)
    mahasiswa.tanggal_lahir = (
        date.fromisoformat(data['tanggal_lahir'])
        if data.get('tanggal_lahir')
        else mahasiswa.tanggal_lahir
    )
    mahasiswa.alamat = data.get('alamat', mahasiswa.alamat)

    return {
        'status': 'success',
        'message': 'Mahasiswa berhasil diperbarui',
        'data': mahasiswa.to_dict()
    }


@view_config(route_name='mahasiswa_detail', request_method='DELETE', renderer='json')
def mahasiswa_delete(request):
    mahasiswa = request.dbsession.query(models.Mahasiswa).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if mahasiswa is None:
        return {
            'status': 'error',
            'message': 'Mahasiswa tidak ditemukan'
        }

    request.dbsession.delete(mahasiswa)

    return {
        'status': 'success',
        'message': 'Mahasiswa berhasil dihapus'
    }